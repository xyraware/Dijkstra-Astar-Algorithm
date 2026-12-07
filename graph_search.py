"""Weighted graph search and reachability helpers."""

import heapq


# Create graph as a dictionary of dictionaries
def create_graph(n=10):
    if n < 0:
        raise ValueError('n must be nonnegative')
    graph = {node: {} for node in range(n)}
    # Line graph with distance 10
    for i in range(n - 1):
        graph[i][i + 1] = 10
        graph[i + 1][i] = 10
    # Add shortcuts
    shortcuts = [(0, 3, 25), (2, 5, 20), (4, 7, 30), (6, 9, 25)]
    for u, v, w in shortcuts:
        if v < n:
            graph[u][v] = w
            graph[v][u] = w
    return graph


# Optimized Dijkstra's algorithm
def dijkstra(graph, start, n):
    dist = [float('inf')] * n
    dist[start] = 0
    pred = [None] * n
    pq = [(0, start)]  # (distance, node)
    visited = set()

    while pq:
        d, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)

        for v, w in graph[u].items():
            if d + w < dist[v]:
                dist[v] = d + w
                pred[v] = u
                heapq.heappush(pq, (dist[v], v))

    return dist, pred


# Count reachable nodes within mileage
def count_reachable(graph, n, mileage):
    counts = {}
    min_count = float('inf')
    min_cities = []

    for start in range(n):
        dist, _ = dijkstra(graph, start, n)
        count = sum(1 for d in dist if d <= mileage)
        counts[start] = count
        if count < min_count:
            min_count = count
            min_cities = [start]
        elif count == min_count:
            min_cities.append(start)

    return counts, min_count, min_cities
