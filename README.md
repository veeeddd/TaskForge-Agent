# 🔨 TaskForge Agent

**Your Autonomous Daily Goal Orchestrator for AI/ML Job Preparation**

An intelligent AI agent that takes your big goal (like "Prepare for AI/ML Engineer job in 30 days") and breaks it down into **maximum 5 practical, prioritized tasks** with realistic deadlines.

### Features
- Breaks down complex goals into actionable daily/weekly tasks
- Assigns Priority (High/Medium/Low)
- Generates logical sequential deadlines
- Persistent memory (remembers previous tasks)
- Fully local & private (runs on Ollama)
- Beautiful Streamlit chat interface

### Tech Stack
- **LangGraph** — Stateful agentic workflows
- **LangChain + Ollama** — Local LLM (qwen2.5:7b)
- **Streamlit** — Clean chat UI
- Custom tools for task saving

### How to Run Locally

1. Install Ollama and pull the model:
   ```bash
   ollama pull qwen2.5:7b
   ollama serve