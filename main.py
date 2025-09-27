import asyncio
import platform
from collections import defaultdict
import pygame
import math
import heapq

FPS = 60

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shortest Path Visualization")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)


def dijkstra_shortest_path(edges, start, end):
    graph = defaultdict(list)
    for city_a, city_b, distance in edges:
        graph[city_a].append((city_b, distance))
        graph[city_b].append((city_a, distance))

    distances = {city: float('infinity') for city in graph}
    distances[start] = 0
    paths = {city: [] for city in graph}
    paths[start] = [start]

    pq = [(0, start, [start])]

    while pq:
        current_distance, current_city, current_path = heapq.heappop(pq)

        if current_city == end:
            return current_distance, current_path

        if current_distance > distances[current_city]:
            continue

        for next_city, weight in graph[current_city]:
            distance = current_distance + weight

            if distance < distances[next_city]:
                distances[next_city] = distance
                new_path = current_path + [next_city]
                paths[next_city] = new_path
                heapq.heappush(pq, (distance, next_city, new_path))

    return float('infinity'), [] if distances[end] == float('infinity') else paths[end]


# Visualization setup
def setup():
    global city_positions
    city_positions = {city: (WIDTH // 2 + int(math.cos(i * 2 * math.pi / len(edges)) * 200),
                             HEIGHT // 2 + int(math.sin(i * 2 * math.pi / len(edges)) * 200))
                      for i, city in enumerate(set(city for edge in edges for city in edge[:2]))}


def draw():
    screen.fill(WHITE)
    font = pygame.font.Font(None, 36)

    # Draw edges
    for city_a, city_b, distance in edges:
        pos_a = city_positions[city_a]
        pos_b = city_positions[city_b]
        pygame.draw.line(screen, BLACK, pos_a, pos_b, 2)
        mid_point = ((pos_a[0] + pos_b[0]) // 2, (pos_a[1] + pos_b[1]) // 2)
        text = font.render(str(distance), True, BLACK)
        screen.blit(text, mid_point)

    # Draw cities
    for city, pos in city_positions.items():
        pygame.draw.circle(screen, BLACK, pos, 10)
        text = font.render(city, True, BLACK)
        screen.blit(text, (pos[0] - 10, pos[1] - 20))

    # Draw shortest path
    if path:
        for i in range(len(path) - 1):
            pos_a = city_positions[path[i]]
            pos_b = city_positions[path[i + 1]]
            pygame.draw.line(screen, RED, pos_a, pos_b, 4)

    pygame.display.flip()


def update_loop():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            return False
    draw()
    return True


async def main():
    global edges, path
    edges = [("city_a", "city_b", 4), ("city_b", "city_c", 3), ("city_a", "city_c", 8)]
    start_city = "city_a"
    end_city = "city_c"
    distance, path = dijkstra_shortest_path(edges, start_city, end_city)
    print(f"Shortest distance: {distance}")
    print(f"Path: {' -> '.join(path)}")
    setup()
    running = True
    while running:
        running = update_loop()
        await asyncio.sleep(1.0 / FPS)


if platform.system() == "Emscripten":
    asyncio.ensure_future(main())
else:
    if __name__ == "__main__":
        asyncio.run(main())