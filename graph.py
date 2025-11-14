# graph.py
class Graph:
    """
    Directed graph implemented with adjacency lists.
    Nodes represent users; edges represent directed relationships (e.g., follows).
    """

    def __init__(self):
        self.nodes = set()
        self.edges = {}

    # -----------------------------
    # INSERTION OPERATIONS
    # -----------------------------
    def add_node(self, node):
        """Add a single node (user) to the graph."""
        if node not in self.nodes:
            self.nodes.add(node)
            self.edges[node] = []

    def add_edge(self, u, v):
        """Add a directed edge u -> v (user u follows user v)."""
        if u not in self.nodes:
            self.add_node(u)
        if v not in self.nodes:
            self.add_node(v)
        if v not in self.edges[u]:
            self.edges[u].append(v)

    # -----------------------------
    # DELETION OPERATIONS
    # -----------------------------
    def remove_edge(self, u, v):
        """Remove a directed edge u -> v if it exists."""
        if u in self.edges and v in self.edges[u]:
            self.edges[u].remove(v)

    def remove_node(self, node):
        """Remove a node and all associated edges."""
        if node in self.nodes:
            self.nodes.remove(node)
            self.edges.pop(node, None)
            for n in self.edges:
                if node in self.edges[n]:
                    self.edges[n].remove(node)

    # -----------------------------
    # SEARCHING OPERATION
    # -----------------------------
    def neighbors(self, node):
        """Return a list of neighbors for the given node."""
        return self.edges.get(node, [])

    # -----------------------------
    # REPRESENTATION
    # -----------------------------
    def __repr__(self):
        """Return a string summary of the graph."""
        return f"Graph(num_nodes={len(self.nodes)}, num_edges={sum(len(v) for v in self.edges.values())})"
