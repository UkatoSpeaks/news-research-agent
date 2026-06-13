from src.graphs.graph_builder import build_graph

graph = build_graph()

query = input("Enter a topic: ")

result = graph.invoke(
    {
        "query": query
    }
)

print(result["report"])