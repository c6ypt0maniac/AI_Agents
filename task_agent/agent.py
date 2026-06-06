import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

import os
import uuid
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.runnables import RunnableConfig
from tools.visit_website import visit_website

load_dotenv()

model = ChatGroq(model="meta-llama/llama-4-scout-17b-16e-instruct", temperature=0)

search = DuckDuckGoSearchRun()

memory = MemorySaver()

tools = [search, visit_website]


agent = create_agent(model, tools, checkpointer=memory)


config:  RunnableConfig = {"configurable": {"thread_id": "123abc"}}
def call_agent(query: str):
    response = agent.invoke({
        "messages": [HumanMessage(content=query)]
    }, config=config)

    for message in response["messages"]:
        print("================{message.type}================")
        print(message.content)
        if hasattr(message, "tool_calls"):
            print(message.tool_calls, '\n')
            
    return response["messages"][-1].content