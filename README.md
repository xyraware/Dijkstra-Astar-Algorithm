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

CI uses Python 3.11 on Linux. Run these commands from the repository root. Interactive examples require a graphical desktop.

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

## Reading the visualization

The A* grid uses orange for the start, cyan for the goal, black for barriers, green for queued cells, red for expanded cells and purple for the reconstructed path. The current 700-pixel window uses a 30-by-30 grid with integer cell widths. Clicks in the unused strip are ignored.

Every improved route gets a new priority queue entry. The search skips stale entries. Run `python demo.py` to compare the displayed A* path length with a NetworkX reference on a grid with a gap and a grid with a solid wall.

## Scope

These are educational algorithm visualizations, not a production robot navigation stack. The A* example uses a four-connected grid with unit movement costs. No performance benchmarks are claimed.

## Verification

Run `python -m unittest discover -v` from the repository root. The GitHub Actions workflow also generates a demonstration under `outputs/` and attaches it to the run.
