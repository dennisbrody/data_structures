# algorithms/bellman_ford.py

def shortest_path(graph, start, goal):
    """
    Bellman-Ford algorithm for shortest path.
    graph: RoutingGraph
    returns: (path_list, travel_seconds)
    """
    if start == goal:
        return [start], 0.0
    
    # Get all nodes from the graph
    nodes = set([start])
    edges = []
    
    # Build edge list and node set
    for u in graph.adj:
        nodes.add(u)
        for v, w in graph.neighbors(u):
            nodes.add(v)
            edges.append((u, v, w))
    
    # Initialize distances
    dist = {node: float('inf') for node in nodes}
    dist[start] = 0.0
    prev = {}
    
    # Relax edges |V| - 1 times
    for _ in range(len(nodes) - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updated = True
        # Early termination if no updates
        if not updated:
            break
    
    # Check if goal is reachable
    if goal not in dist or dist[goal] == float('inf'):
        return [start], float('inf')
    
    # Reconstruct path
    path = [goal]
    cur = goal
    while cur != start:
        if cur not in prev:
            return [start], float('inf')
        cur = prev[cur]
        path.append(cur)
    path.reverse()
    
    return path, dist[goal]