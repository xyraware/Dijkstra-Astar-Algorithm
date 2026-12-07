"""Run the interactive search algorithm on deterministic grids without user input."""
from pathlib import Path
import runpy

import matplotlib.pyplot as plt
import networkx as nx
import pygame

astar = runpy.run_path(str(Path(__file__).with_name("A-starAlgo.py")))


def solve(blocked, goal=(6, 6)):
    grid = astar["make_grid"](7, 70)
    graph = nx.grid_2d_graph(7, 7)
    graph.remove_nodes_from(blocked)
    for x, y in blocked:
        grid[x][y].set_type(astar["BARRIER"])
    for row in grid:
        for cell in row:
            cell.update_neighbors(grid)
    grid[0][0].set_type(astar["START"])
    grid[goal[0]][goal[1]].set_type(astar["END"])
    found = astar["algorithm"](lambda: None, grid, grid[0][0], grid[goal[0]][goal[1]])
    interior = [cell.get_pos() for row in grid for cell in row if cell.type == astar["PATH"]]
    cost = (len(interior) + int(goal != (0, 0))) if found else None
    reference = nx.shortest_path_length(graph, (0, 0), goal) if nx.has_path(graph, (0, 0), goal) else None
    if cost != reference:
        raise AssertionError((cost, reference))
    return grid, cost


def main():
    pygame.display.init()
    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    for ax, wall in zip(axes, (range(6), range(7))):
        grid, cost = solve([(3, y) for y in wall])
        ax.imshow([[grid[x][y].type for x in range(7)] for y in range(7)], origin="lower")
        ax.set_title(f"A* path: {cost} steps" if cost is not None else "Goal unreachable")
        ax.set(xlabel="Grid column", ylabel="Grid row")
    fig.tight_layout()
    Path("outputs").mkdir(exist_ok=True)
    fig.savefig("outputs/grid-search.png")
    plt.close(fig)
    pygame.quit()


if __name__ == "__main__":
    main()
