from langgraph.graph import StateGraph,END

from src.state.research_state import ResearchState

from src.nodes.search_node import search_node
from src.nodes.report_node import report_node
from src.nodes.summarize_node import summarize_node

def build_graph():

    graph=StateGraph(ResearchState)

    graph.add_node("search",search_node)
    graph.add_node("summarize",summarize_node)
    graph.add_node("report",report_node)

    graph.set_entry_point("search")

    graph.add_edge("search","summarize")
    graph.add_edge("summarize","report")
    graph.add_edge("report",END)

    return graph.compile()