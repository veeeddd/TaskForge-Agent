from typing import Annotated, TypedDict, List, Dict
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
import datetime
import json

from tools import save_tasks, load_tasks

# State definition
class AgentState(TypedDict):
    messages: Annotated[list, "add_messages"]
    tasks: List[Dict]

# LLM setup
llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0.2,
    num_ctx=8192,
)

# Tools
tools = [save_tasks]
llm_with_tools = llm.bind_tools(tools)

# System Prompt (Clean & Fixed)
SYSTEM_PROMPT = f"""You are TaskForge Agent. Break any goal into **maximum 5** practical tasks for AI/ML job preparation.

Rules (very strict):
- Maximum 5 tasks only.
- Keep each task very short and clean.
- Use this exact format for every task:

• Task Name
  Priority: High/Medium/Low
  Deadline: YYYY-MM-DD
  • 1 short action point

- Dates must start from 2026-04-06 onwards and be in increasing order.
- Total response should be short and motivating.

Current date: 2026-04-05
"""

def agent_node(state: AgentState):
    """Main agent node"""
    messages = state["messages"]
    system_msg = SystemMessage(content=SYSTEM_PROMPT)
    
    existing_tasks = load_tasks()
    if existing_tasks:
        context = f"\nPrevious saved tasks: {len(existing_tasks)} tasks in memory."
        messages = [system_msg] + [HumanMessage(content=context)] + messages
    else:
        messages = [system_msg] + messages
    
    response = llm_with_tools.invoke(messages)
    
    return {"messages": [response], "tasks": existing_tasks}

# Build LangGraph
def build_taskforge_graph():
    graph = StateGraph(AgentState)
    
    graph.add_node("agent", agent_node)
    graph.add_node("tools", ToolNode(tools))
    
    graph.add_edge(START, "agent")
    graph.add_conditional_edges(
        "agent",
        tools_condition,
        {"tools": "tools", "__end__": END}
    )
    graph.add_edge("tools", "agent")
    
    memory = MemorySaver()
    return graph.compile(checkpointer=memory)

# Compile the agent
taskforge_agent = build_taskforge_graph()