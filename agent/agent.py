import os
from dotenv import load_dotenv

from langchain.agents import initialize_agent, AgentType
from langchain_groq import ChatGroq

from .tools import search_tool, read_file

load_dotenv()

def build_agent():
    llm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model="llama3-8b-8192"
    )

    tools = [search_tool, read_file]

    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

    return agent

def run_agent(query: str):
    agent = build_agent()
    result = agent.run(query)

    with open("agent_output.txt", "w", encoding="utf-8") as f:
        f.write(result)

    return result
