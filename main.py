# main.py
from graph import Graph
from centrality import degree_centrality, approximate_betweenness
from pagerank import pagerank
from visualize import draw_graph

def build_sample_graph():
    """Create a small sample graph for testing."""
    G = Graph()
    edges = [
        ("Alice", "Bob"),
        ("Alice", "Charlie"),
        ("Bob", "Charlie"),
        ("Charlie", "Alice"),
        ("Bob", "Eve"),
        ("Eve", "Frank"),
        ("Frank", "Charlie"),
        ("Charlie", "Eve")
    ]
    for u, v in edges:
        G.add_edge(u, v)
    return G


def main():
    print("=== Social Network Analysis - Proof of Concept ===\n")

    # Build sample graph
    G = build_sample_graph()
    print(G)
    draw_graph(G, title="Initial Network Structure")

    # INSERTION
    print("\n[1] Insertion Test:")
    G.add_edge("Grace", "Alice")
    print("Added node and edge: Grace -> Alice")
    draw_graph(G, title="After Insertion of Grace -> Alice")

    # SEARCHING
    print("\n[2] Neighbor Search:")
    print("Neighbors of Alice:", G.neighbors("Alice"))

    # DELETION
    print("\n[3] Deletion Test:")
    G.remove_edge("Alice", "Charlie")
    print("Removed edge Alice -> Charlie")
    G.remove_node("Frank")
    print("Removed node Frank")
    draw_graph(G, title="After Deletion of Alice->Charlie and Node Frank")

    # METRIC COMPUTATION
    print("\n[4] Traversal and Metrics:")
    deg_cent = degree_centrality(G)
    pr = pagerank(G)

    print("Degree Centrality:", deg_cent)
    print("PageRank:", pr)

    draw_graph(G, metric_dict=pr, title="PageRank Visualization")

    print("\n=== Proof of Concept Execution Complete ===")


if __name__ == "__main__":
    main()
