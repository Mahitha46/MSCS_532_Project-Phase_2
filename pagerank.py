# pagerank.py
def pagerank(graph, damping=0.85, max_iter=100, tol=1.0e-6):
    """Compute PageRank for a directed graph."""
    nodes = list(graph.nodes)
    N = len(nodes)
    if N == 0:
        return {}

    rank = {node: 1.0 / N for node in nodes}

    for i in range(max_iter):
        new_rank = {node: (1 - damping) / N for node in nodes}
        for node in nodes:
            neighbors = graph.neighbors(node)
            if neighbors:
                share = rank[node] / len(neighbors)
                for nbr in neighbors:
                    new_rank[nbr] += damping * share
            else:
                # Handle dangling nodes (no outgoing edges)
                for nbr in nodes:
                    new_rank[nbr] += damping * rank[node] / N

        diff = sum(abs(new_rank[n] - rank[n]) for n in nodes)
        rank = new_rank
        if diff < tol:
            break
    return rank
