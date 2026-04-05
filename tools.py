import json
from datetime import datetime
from typing import List, Dict

def break_down_goal(goal: str) -> List[Dict]:
    """Goal ko realistic daily tasks mein break down karta hai"""
    # Yeh function LLM ko call karega graph mein, yahan sirf structure return
    return []  # actual logic graph mein handle hogi

def calculate_priority(task: str) -> str:
    """Task ki priority decide karta hai (High/Medium/Low)"""
    return "Medium"  # placeholder, LLM decide karega

def save_tasks(tasks: List[Dict]) -> str:
    """Save the list of tasks to memory.json"""
    try:
        data = {
            "last_updated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "tasks": tasks
        }
        with open("memory.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return f"✅ Successfully saved {len(tasks)} tasks to memory!"
    except Exception as e:
        return f"❌ Failed to save tasks: {str(e)}"

def load_tasks() -> List[Dict]:
    """Load previous tasks from memory"""
    try:
        with open("memory.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("tasks", [])
    except:
        return []