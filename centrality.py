# centrality.py
from collections import deque, defaultdict
import random

def degree_centrality(graph):
    """Compute degree centrality for all nodes."""
    centrality = {}
    for node in graph.nodes:
        centrality[node] = len(graph.edges.get(node, []))
    return centrality


def approximate_betweenness(graph, k=20):
    """Approximate betweenness centrality using BFS sampling."""
    betweenness = defaultdict(float)
    nodes = list(graph.nodes)
    if not nodes:
        return {}

    sample_nodes = random.sample(nodes, min(k, len(nodes)))

    for s in sample_nodes:
        S = []
        P = defaultdict(list)
        sigma = defaultdict(float)
        D = {}

        sigma[s] = 1.0
        D[s] = 0
        Q = deque([s])

        # BFS traversal
        while Q:
            v = Q.popleft()
            S.append(v)
            for w in graph.edges.get(v, []):
                if w not in D:
                    Q.append(w)
                    D[w] = D[v] + 1
                if D[w] == D[v] + 1:
                    sigma[w] += sigma[v]
                    P[w].append(v)

        # Accumulation
        delta = defaultdict(float)
        while S:
            w = S.pop()
            for v in P[w]:
                delta[v] += (sigma[v] / sigma[w]) * (1 + delta[w])
            if w != s:
                betweenness[w] += delta[w]

    # Normalize
    scale = 1 / len(sample_nodes)
    for v in betweenness:
        betweenness[v] *= scale

    return dict(betweenness)
