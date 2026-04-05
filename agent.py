from graph import taskforge_agent
from langchain_core.messages import HumanMessage
import json

def run_agent(query: str, thread_id: str = "1"):
    config = {"configurable": {"thread_id": thread_id}}
    
    for chunk in taskforge_agent.stream(
        {"messages": [HumanMessage(content=query)]},
        config,
        stream_mode="values"
    ):
        chunk["messages"][-1].pretty_print()

if __name__ == "__main__":
    print("TaskForge Agent started! (Ollama mode)")
    print("Type 'exit' to quit\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break
        run_agent(user_input)