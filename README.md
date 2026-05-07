# 🚀 Antigravity: Autonomous AI Software Factory

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![CrewAI](https://img.shields.io/badge/Orchestration-CrewAI-orange.svg)](https://crewai.com)
[![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-green.svg)](https://aistudio.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Antigravity** is a multi-agent autonomous system designed to transform raw software ideas into production-ready codebases. By orchestrating specialized AI agents (Architects and Developers), it handles the entire lifecycle of software creation—from architectural planning to modular implementation.

---

## ✨ Key Features

- **Autonomous Orchestration:** Uses CrewAI to coordinate specialized agents.
- **Architectural Intelligence:** A Senior Software Architect agent plans the system design, folder structure, and component interaction.
- **Production-Ready Code:** A Senior Developer agent translates plans into PEP-8 compliant Python code.
- **Smart Parsing:** Advanced regex-based engine to extract and organize files from AI-generated outputs.
- **Modern UI Support:** Capable of generating sophisticated GUI applications (Tkinter, CustomTkinter) and web-based dashboards.

---

## 🛠️ Architecture

Antigravity operates on a two-tier agentic workflow:

1.  **The Planning Layer (Architect Agent):** Analyzes the user's idea and generates a comprehensive technical specification (`ARCHITECTURE.md`).
2.  **The Execution Layer (Coder Agent):** Takes the blueprint and builds every required file, ensuring clean code and proper documentation.

---

## 🚀 Quick Start

### 1. Clone & Setup
```bash
git clone https://github.com/rohitcharak123/Antigravity-AI-Factory.git
cd Antigravity-AI-Factory
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment
Create a `.env` file based on `.env.example`:
```env
GEMINI_API_KEY=your_key_here
```

### 3. Generate a Project
```bash
python main.py "A professional stock market dashboard with real-time tracking"
```

---

## 📈 Example Output (SkyCast Weather)

The following dashboard was generated autonomously in under 5 minutes:

![SkyCast Weather Dashboard](docs/assets/skycast_mockup.png)

---

## 📄 Documentation

For deep dives into the system logic, refer to:
- [Architecture Overview](docs/ARCHITECTURE.md)
- [Agent Specifications](src/agents.py)

---

## 🤝 Contributing

Contributions are welcome! If you have ideas for new agents or better parsing logic, feel free to open a PR.

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---

**Developed by [Rohit Singh](https://github.com/rohitcharak123)**
*"Automating the future of software development."*
