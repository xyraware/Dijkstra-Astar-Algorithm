import unittest

from graph_search import create_graph, dijkstra, count_reachable


class GraphSearchTests(unittest.TestCase):
    def setUp(self):
        self.graph = {0: {1: 9, 2: 2}, 1: {}, 2: {1: 3}, 3: {}}

    def test_shorter_route(self):
        distances, predecessors = dijkstra(self.graph, 0, 4)
        self.assertEqual(distances[:3], [0, 5, 2])
        self.assertEqual(predecessors[:3], [None, 2, 0])

    def test_unreachable_node(self):
        distances, predecessors = dijkstra(self.graph, 0, 4)
        self.assertEqual(distances[3], float("inf"))
        self.assertIsNone(predecessors[3])

    def test_reachability(self):
        counts, minimum, cities = count_reachable(self.graph, 4, 5)
        self.assertEqual(counts, {0: 3, 1: 1, 2: 2, 3: 1})
        self.assertEqual((minimum, cities), (1, [1, 3]))

    def test_default_shortcuts(self):
        graph = create_graph()
        self.assertEqual(graph[2][5], 20)
        self.assertEqual(graph[5][2], 20)

    def test_small_graphs(self):
        for size in range(10):
            graph = create_graph(size)
            self.assertEqual(set(graph), set(range(size)))
            for neighbors in graph.values():
                self.assertTrue(set(neighbors) <= set(graph))
        self.assertEqual(dijkstra(create_graph(1), 0, 1), ([0], [None]))
