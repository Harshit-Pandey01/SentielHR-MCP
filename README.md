# SentielHR-MCP (Agentic AI HR System) 🤖🏢

**SentielHR-MCP** is an advanced, production-grade Model Context Protocol (MCP) server that transforms traditional leave management into an intelligent, agentic experience. Built with **Google Gemini 2.0 Flash**, it provides "Reasoning-as-a-Service" to help HR departments identify burnout, manage team capacity, and make data-driven decisions.

---

## 🌟 Why SentielHR?
Traditional HR systems are passive databases. **SentielHR** is a thinking agent. It doesn't just record that an employee is off; it analyzes *why* they are asking for leave and how it affects the individual's well-being.

### 🧠 Key Features
* **Burnout Detection Engine:** Leverages Gemini 2.0 to perform sentiment analysis on unstructured leave notes, assigning a **Burnout Risk Score (1-10)** to flag employees requiring support.
* **Intelligent Decision Support:** Provides structured reasoning (Approve/Flag/Discuss) based on urgency and historical patterns.
* **Stateful Persistence:** Integrated **SQLite** backend ensures that employee balances and request histories persist across server restarts.
* **Collision Detection:** Automated business logic to prevent operational bottlenecks by limiting overlapping leaves within teams.
* **MCP Architecture:** Built on the Model Context Protocol, allowing the server to be integrated with AI clients like Claude Desktop or custom autonomous agents.

---

## 🛠️ Technical Stack
* **AI Engine:** Google GenAI SDK v1.0 (Gemini 2.0 Flash)
* **Framework:** FastMCP (Model Context Protocol)
* **Database:** SQLite3
* **Package Manager:** `uv`

---

## 🚀 Getting Started

### 1. Prerequisites
* Python 3.10+
* A **Gemini API Key** from [Google AI Studio](https://aistudio.google.com/).

### 2. Installation
```bash
git clone [https://github.com/yourusername/SentielHR-MCP.git](https://github.com/yourusername/SentielHR-MCP.git)
cd SentielHR-MCP
uv sync
echo "GEMINI_API_KEY=your_key_here" > .env