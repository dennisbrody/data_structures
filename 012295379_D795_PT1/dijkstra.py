# algorithms/dijkstra.py
import heapq

def shortest_path(graph, start, goal):
    """
    graph: RoutingGraph (has .neighbors(node) -> list[(nbr, weight)])
    returns: (path_list, travel_seconds)
    """
    if start == goal:
        return [start], 0.0

    dist = {start: 0.0}
    prev = {}
    pq = [(0.0, start)]
    seen = set()

    while pq:
        d, u = heapq.heappop(pq)
        if u in seen:
            continue
        seen.add(u)
        if u == goal:
            break
        for v, w in graph.neighbors(u):
            nd = d + float(w)
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))

    if goal not in dist:
        return [start], float('inf')
    path = [goal]
    cur = goal
    while cur != start:
        cur = prev[cur]
        path.append(cur)
    path.reverse()
    return path, dist[goal]
