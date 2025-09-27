from collections import defaultdict
import heapq
import networkx as nx
import matplotlib.pyplot as plt


# Create graph as a dictionary of dictionaries
def create_graph(n=10):
    graph = defaultdict(dict)
    # Line graph with distance 10
    for i in range(n - 1):
        graph[i][i + 1] = 10
        graph[i + 1][i] = 10
    # Add shortcuts
    shortcuts = [(0, 3, 25), (2, 5, 20), (4, 7, 30), (6, 9, 25)]
    for u, v, w in shortcuts:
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


# Visualize graph and shortest path
def visualize_graph(graph, start_node=0, end_node=9):
    G = nx.Graph()
    for u in range(10):
        G.add_node(u)
    for u, neighbors in graph.items():
        for v, w in neighbors.items():
            if u < v:  # Avoid duplicate edges
                G.add_edge(u, v, weight=w)

    # Get shortest path
    dist, pred = dijkstra(graph, start_node, 10)
    path_nodes = []
    path_edges = []
    current = end_node
    while current is not None:
        path_nodes.append(current)
        prev = pred[current]
        if prev is not None:
            path_edges.append((min(prev, current), max(prev, current)))
        current = prev
    path_nodes.reverse()

    # Create figure with two subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Use circular layout for clarity
    pos = nx.circular_layout(G)

    # Original graph
    nx.draw(G, pos, ax=ax1, with_labels=True, node_color='lightblue', node_size=500, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'), ax=ax1)
    ax1.set_title("Original Graph")

    # Graph with highlighted shortest path
    nx.draw(G, pos, ax=ax2, with_labels=True, node_color='lightblue', node_size=500, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'), ax=ax2)
    nx.draw_networkx_nodes(G, pos, nodelist=path_nodes, node_color='lightgreen', node_size=500, ax=ax2)
    nx.draw_networkx_nodes(G, pos, nodelist=[start_node], node_color='orange', node_size=700, ax=ax2)
    nx.draw_networkx_nodes(G, pos, nodelist=[end_node], node_color='purple', node_size=700, ax=ax2)
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=2, ax=ax2)
    ax2.set_title(f"Shortest Path from Node {start_node} to Node {end_node} (Distance: {dist[end_node]})")

    plt.tight_layout()
    plt.show()


# Main execution
def main():
    n = 10
    mileage = 50
    graph = create_graph(n)

    # Compute reachable counts
    counts, min_count, min_cities = count_reachable(graph, n, mileage)

    # Output results
    print("Graph is a line 0-1-2-...-191 with each edge 10, plus shortcuts: 0-3:25, 2-5:20, 4-7:30, 6-9:25")
    print(f"Mileage: {mileage}")
    print("Reachable counts from each city:")
    for city, count in counts.items():
        print(f"From {city}: {count}")
    print(f"Minimal count: {min_count}, cities: {min_cities}")

    # Visualize
    visualize_graph(graph)


if __name__ == "__main__":
    main()