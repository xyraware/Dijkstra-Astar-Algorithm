# Dijkstra and A* Pathfinding

A collection of Python experiments with shortest-path algorithms on weighted graphs and two-dimensional grids. The scripts show how a path is constructed and how obstacles affect grid-based search.

## Examples

| Script | Description |
| --- | --- |
| `DijkstraFirst.py` | Distances and reachable nodes in a weighted graph |
| `DijkstraSecond.py` | Path reconstruction and graph visualization |
| `DijkstraThird.py` | Dijkstra with a visited set and reusable graph functions |
| `theFirstTry.py` | Small Pygame shortest-path example |
| `A-starAlgo.py` | Interactive grid search using Manhattan distance |

## Setup

Use Python 3 and a virtual environment:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```bash
python DijkstraThird.py
python A-starAlgo.py
```

In the A* window, left-click to set the start, then the goal, then obstacles. Right-click removes a cell. Press Space to search and C to reset.

## Scope

These are educational algorithm visualizations, not a production robot navigation stack. The A* example uses a four-connected grid with unit movement costs. No performance benchmarks are claimed.
