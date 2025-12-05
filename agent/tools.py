from duckduckgo_search import DDGS
from langchain.tools import tool

def search_ddg(query: str):
    with DDGS() as ddg:
        results = ddg.text(query, max_results=5)
        return results

@tool
def search_tool(query: str):
    """Perform a DuckDuckGo search"""
    return search_ddg(query)

@tool
def read_file(path: str):
    """Read file content"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error: {e}"
