from crewai.tools import tool
# from langchain_community.tools import DuckDuckGoSearchRun

# search = DuckDuckGoSearchRun()

@tool
def ddg_search_tool(query: str) -> str:
    # """Run a DuckDuckGo search and return titles and snippets of top results."""
    # results = ""
    # return "\n".join(f"- {r['title']}: {r['snippet']}" for r in results[:5])
    """
    Placeholder DuckDuckGo search tool — returns a fixed result.
    """
    return "- Sample Title: Sample snippet about " + query