import streamlit as st
from graph import taskforge_agent
from langchain_core.messages import HumanMessage
import json
from datetime import datetime

st.set_page_config(page_title="TaskForge Agent", page_icon="🔨", layout="wide")
st.title("🔨 TaskForge Agent")
st.caption("Your Autonomous Daily Goal Orchestrator • Powered by Ollama")

# Sidebar
with st.sidebar:
    st.header("About")
    st.write("Break big goals into daily tasks with priorities and memory.")
    st.write("All processing happens locally with Ollama.")
    
    if st.button("Clear Memory"):
        try:
            with open("memory.json", "w") as f:
                json.dump([], f)
            st.success("Memory cleared!")
        except:
            pass

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Enter your goal, e.g., 'Mujhe AI/ML job ke liye 30 days mein prepare karna hai'"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking and planning..."):
            config = {"configurable": {"thread_id": "taskforge_session"}}
            
            input_messages = [HumanMessage(content=prompt)]
            
            response = taskforge_agent.invoke(
                {"messages": input_messages},
                config
            )
            
            final_response = response["messages"][-1].content
            st.markdown(final_response)
            
            # Save last tasks if any
            if "tasks" in response:
                try:
                    with open("memory.json", "w", encoding="utf-8") as f:
                        json.dump(response.get("tasks", []), f, indent=2)
                except:
                    pass
    
    st.session_state.messages.append({"role": "assistant", "content": final_response})

st.caption("Pro tip: Goal clear likho → better tasks milega")