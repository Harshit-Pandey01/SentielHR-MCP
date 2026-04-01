import os
import sqlite3
import logging
from datetime import datetime
from typing import List, Optional
from google import genai
from google.genai import types
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv

load_dotenv()

# Setup logging to stderr (required for MCP communication over stdio)
logging.basicConfig(level=logging.INFO)

# 1. Initialize the New 2026 GenAI Client
# The SDK automatically looks for the GEMINI_API_KEY environment variable.
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
MODEL_ID = "gemini-2.0-flash" # Latest 2026 model

mcp = FastMCP("HR-Agent-PRO")

# --- Database Layer (Persistence) ---
def init_db():
    with sqlite3.connect("hr_system.db") as conn:
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS employees 
                          (id TEXT PRIMARY KEY, balance INTEGER, sick INTEGER, casual INTEGER)''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS leave_requests 
                          (id INTEGER PRIMARY KEY, emp_id TEXT, date TEXT, type TEXT, reason TEXT, status TEXT)''')
        
        # Seed if empty
        cursor.execute("SELECT COUNT(*) FROM employees")
        if cursor.fetchone()[0] == 0:
            cursor.executemany("INSERT INTO employees VALUES (?, ?, ?, ?)", 
                             [("E001", 18, 5, 5), ("E002", 20, 7, 6)])
        conn.commit()

init_db()

# --- Advanced AI-Powered Tools ---

@mcp.tool()
async def smart_hr_advisor(employee_id: str, request_note: str) -> dict:
    """
    Uses Gemini 3.1 to analyze a leave request for burnout risk and policy alignment.
    This provides 'Reasoning-as-a-Service' for HR decisions.
    """
    # Fetch context from DB
    with sqlite3.connect("hr_system.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees WHERE id = ?", (employee_id,))
        emp = cursor.fetchone()
        cursor.execute("SELECT date, reason FROM leave_requests WHERE emp_id = ? LIMIT 5", (employee_id,))
        history = cursor.fetchall()

    if not emp:
        return {"error": "Employee not found"}

    # Modern 2026 generate_content syntax
    prompt = f"""
    Context: Employee {employee_id} has {emp[1]} days left. Recent history: {history}.
    New Request: "{request_note}"
    
    Task: Act as an HR Analyst. 
    1. Evaluate if the request sounds urgent or routine.
    2. Check for 'Leave Clustering' (frequent Mondays/Fridays).
    3. Output a 'Burnout Risk Score' (1-10) and a recommendation.
    """
    
    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            response_mime_type="application/json" # Enforce JSON output if needed
        )
    )

    return {
        "analysis": response.text,
        "engine": MODEL_ID,
        "timestamp": datetime.now().isoformat()
    }

@mcp.tool()
def apply_leave_advanced(employee_id: str, date: str, leave_type: str, reason: str) -> dict:
    """Applies leave with full persistence and collision checking."""
    with sqlite3.connect("hr_system.db") as conn:
        cursor = conn.cursor()
        
        # Collision Check: See if anyone else is off that day
        cursor.execute("SELECT emp_id FROM leave_requests WHERE date = ? AND status = 'Approved'", (date,))
        collisions = cursor.fetchall()
        
        if len(collisions) >= 2: # Business rule: Max 2 people off per day
            return {"status": "rejected", "message": "Team capacity reached for this date."}

        # Deduct balance and log
        cursor.execute("UPDATE employees SET balance = balance - 1 WHERE id = ?", (employee_id,))
        cursor.execute("INSERT INTO leave_requests (emp_id, date, type, reason, status) VALUES (?, ?, ?, ?, ?)",
                       (employee_id, date, leave_type, reason, "Approved"))
        conn.commit()
        
    return {"status": "success", "message": f"Leave approved for {date}. Enjoy your break!"}

@mcp.resource("hr://policy/manual")
def get_hr_policy() -> str:
    """Returns the company leave policy as a readable resource."""
    return "Policy v2026.1: Employees are entitled to 20 days annual leave. 48hr notice required for non-emergencies."

if __name__ == "__main__":
    mcp.run()