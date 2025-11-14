# routing_graph.py
from collections import defaultdict
from config import GRAPH_UNDIRECTED

class RoutingGraph:
    def __init__(self):
        self.adj = defaultdict(list)

    def add_edge(self, u, v, w: float):
        self.adj[u].append((v, float(w)))
        if GRAPH_UNDIRECTED:
            self.adj[v].append((u, float(w)))

    def neighbors(self, u):
        return self.adj.get(u, [])

    def __contains__(self, node):
        return node in self.adj

    def __repr__(self):
        return f"RoutingGraph(nodes={len(self.adj)})"
