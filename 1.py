import heapq
from collections import defaultdict
import networkx as nx
import matplotlib.pyplot as plt

n = 10  # 10 cities
graph = defaultdict(list)

# Build line graph with distance 10 each
for i in range(9):
    w = 10
    graph[i].append((i+1, w))
    graph[i+1].append((i, w))

# Add shortcuts
graph[0].append((3, 25))
graph[3].append((0, 25))
graph[2].append((5, 20))
graph[5].append((2, 20))
graph[4].append((7, 30))
graph[7].append((4, 30))
graph[6].append((9, 25))
graph[9].append((6, 25))

mileage = 50
inf = float('inf')

# Dijkstra function
def dijkstra(start):
    dist = [inf] * n
    dist[start] = 0
    pq = [(0, start)]  # (distance, city)
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist

# Compute for each start
counts = {}
min_count = inf
min_cities = []
for s in range(n):
    dists = dijkstra(s)
    count = sum(1 for d in dists if d <= mileage and d != inf)
    counts[s] = count
    if count < min_count:
        min_count = count
        min_cities = [s]
    elif count == min_count:
        min_cities.append(s)

# Output
print("Graph is a line 0-1-2-...-9 with each edge 10, plus shortcuts: 0-3:25, 2-5:20, 4-7:30, 6-9:25")
print(f"Mileage: {mileage}")
print("Reachable counts from each city:")
for s, c in counts.items():
    print(f"From {s}: {c}")
print(f"Minimal count: {min_count}, cities: {min_cities}")

# Visualization
G = nx.Graph()
for u in range(10):
    G.add_node(u)
for u in graph:
    for v, w in graph[u]:
        if u < v:  # avoid duplicates
            G.add_edge(u, v, weight=w)

pos = nx.spring_layout(G)  # auto positions
nx.draw(G, pos, with_labels=True, node_color='lightblue')
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.show()  # displays the graph