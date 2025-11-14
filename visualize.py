# visualize.py
import matplotlib.pyplot as plt
import networkx as nx

def convert_to_nx(graph):
    """Convert custom Graph object to a NetworkX directed graph."""
    G_nx = nx.DiGraph()
    for node in graph.nodes:
        G_nx.add_node(node)
    for u, neighbors in graph.edges.items():
        for v in neighbors:
            G_nx.add_edge(u, v)
    return G_nx


def draw_graph(graph, metric_dict=None, title="Social Network Graph"):
    """
    Visualize the social network graph.
    Node color and size reflect metric values if provided.
    """
    G_nx = convert_to_nx(graph)
    pos = nx.spring_layout(G_nx, seed=42)

    # Always create figure and axis explicitly
    fig, ax = plt.subplots(figsize=(8, 6))

    if metric_dict:
        values = [metric_dict.get(n, 0.1) for n in G_nx.nodes()]
        nodes = nx.draw(
            G_nx,
            pos,
            with_labels=True,
            node_color=values,
            cmap=plt.cm.viridis,
            node_size=[3000 * v for v in values],
            edge_color="gray",
            font_size=9,
            arrows=True,
            ax=ax
        )
        ax.set_title(title + " (Metric Visualization)", fontsize=13)

        # Proper colorbar fix: tie it to the current axis
        sm = plt.cm.ScalarMappable(cmap=plt.cm.viridis)
        sm.set_array(values)
        cbar = fig.colorbar(sm, ax=ax, orientation="vertical", fraction=0.046, pad=0.04)
        cbar.set_label("Metric Value")

    else:
        nx.draw(
            G_nx,
            pos,
            with_labels=True,
            node_color="lightblue",
            node_size=2000,
            edge_color="gray",
            font_size=9,
            arrows=True,
            ax=ax
        )
        ax.set_title(title, fontsize=13)

    ax.axis("off")
    fig.tight_layout()
    plt.show()
