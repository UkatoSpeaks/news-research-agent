from src.tools.tavily_tool import tavily_tool

def search_node(state):
    search_results=tavily_tool.search_news(
        query=state["query"]
    )

    return {
        "search_results":search_results
    }