"""
Unit tests for the shortest path algorithms.
"""

import unittest
import sys
import os
import numpy as np

# Add the current directory to the path so we can import our module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from graph_shortest_path import Graph, ShortestPathFinder


class TestGraph(unittest.TestCase):
    """Test cases for the Graph class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.graph = Graph()
    
    def test_add_vertex(self):
        """Test adding vertices to the graph."""
        self.graph.add_vertex('A')
        self.graph.add_vertex('B')
        
        self.assertIn('A', self.graph.vertices)
        self.assertIn('B', self.graph.vertices)
        self.assertEqual(len(self.graph.vertices), 2)
    
    def test_add_edge(self):
        """Test adding edges to the graph."""
        self.graph.add_edge('A', 'B', 5)
        
        self.assertIn('A', self.graph.vertices)
        self.assertIn('B', self.graph.vertices)
        self.assertEqual(self.graph.edges['A']['B'], 5)
    
    def test_get_neighbors(self):
        """Test getting neighbors of a vertex."""
        self.graph.add_edge('A', 'B', 5)
        self.graph.add_edge('A', 'C', 3)
        self.graph.add_edge('B', 'D', 2)
        
        neighbors = self.graph.get_neighbors('A')
        self.assertEqual(neighbors, {'B': 5, 'C': 3})
        
        neighbors = self.graph.get_neighbors('B')
        self.assertEqual(neighbors, {'D': 2})
        
        neighbors = self.graph.get_neighbors('C')
        self.assertEqual(neighbors, {})
    
    def test_get_vertices(self):
        """Test getting all vertices."""
        self.graph.add_edge('A', 'B', 5)
        self.graph.add_edge('C', 'D', 3)
        
        vertices = self.graph.get_vertices()
        self.assertEqual(set(vertices), {'A', 'B', 'C', 'D'})


class TestShortestPathFinder(unittest.TestCase):
    """Test cases for the ShortestPathFinder class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.graph = Graph()
        
        # Create a simple test graph
        edges = [
            ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
            ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('B', 'E', 3)
        ]
        
        for from_vertex, to_vertex, weight in edges:
            self.graph.add_edge(from_vertex, to_vertex, weight)
    
    def test_dijkstra_basic(self):
        """Test Dijkstra's algorithm with basic case."""
        distances, previous = ShortestPathFinder.dijkstra(self.graph, 'A', 'E')
        
        # Expected shortest path: A -> C -> D -> E (distance: 2 + 8 + 2 = 12)
        # But actually: A -> B -> E (distance: 4 + 3 = 7)
        self.assertEqual(distances['E'], 7)
        
        path = ShortestPathFinder.reconstruct_path(previous, 'A', 'E')
        self.assertEqual(path, ['A', 'B', 'E'])
    
    def test_dijkstra_all_vertices(self):
        """Test Dijkstra's algorithm finding paths to all vertices."""
        distances, previous = ShortestPathFinder.dijkstra(self.graph, 'A')
        
        # Check distances from A to all vertices
        expected_distances = {
            'A': 0,
            'B': 4,
            'C': 2,
            'D': 9,  # A -> B -> D
            'E': 7   # A -> B -> E
        }
        
        for vertex, expected_distance in expected_distances.items():
            self.assertEqual(distances[vertex], expected_distance)
    
    def test_dijkstra_no_path(self):
        """Test Dijkstra's algorithm when no path exists."""
        # Add isolated vertex
        self.graph.add_vertex('F')
        
        distances, previous = ShortestPathFinder.dijkstra(self.graph, 'A', 'F')
        self.assertEqual(distances['F'], float('infinity'))
        
        path = ShortestPathFinder.reconstruct_path(previous, 'A', 'F')
        self.assertEqual(path, [])
    
    def test_bellman_ford_basic(self):
        """Test Bellman-Ford algorithm with basic case."""
        distances, previous = ShortestPathFinder.bellman_ford(self.graph, 'A')
        
        # Should give same results as Dijkstra for this graph
        expected_distances = {
            'A': 0,
            'B': 4,
            'C': 2,
            'D': 9,
            'E': 7
        }
        
        for vertex, expected_distance in expected_distances.items():
            self.assertEqual(distances[vertex], expected_distance)
    
    def test_bellman_ford_negative_weights(self):
        """Test Bellman-Ford algorithm with negative weights."""
        # Create graph with negative weights
        neg_graph = Graph()
        neg_graph.add_edge('A', 'B', 4)
        neg_graph.add_edge('B', 'C', -2)
        neg_graph.add_edge('C', 'D', 3)
        neg_graph.add_edge('A', 'D', 8)
        
        distances, previous = ShortestPathFinder.bellman_ford(neg_graph, 'A')
        
        # A -> B -> C -> D should be shorter than A -> D
        self.assertEqual(distances['D'], 5)  # 4 + (-2) + 3 = 5
        
        path = ShortestPathFinder.reconstruct_path(previous, 'A', 'D')
        self.assertEqual(path, ['A', 'B', 'C', 'D'])
    
    def test_bellman_ford_negative_cycle(self):
        """Test Bellman-Ford algorithm with negative cycle."""
        # Create graph with negative cycle
        cycle_graph = Graph()
        cycle_graph.add_edge('A', 'B', 1)
        cycle_graph.add_edge('B', 'C', 1)
        cycle_graph.add_edge('C', 'A', -3)  # Creates negative cycle
        
        distances, previous = ShortestPathFinder.bellman_ford(cycle_graph, 'A')
        
        # Should detect negative cycle
        self.assertIsNone(distances)
        self.assertIsNone(previous)
    
    def test_floyd_warshall_basic(self):
        """Test Floyd-Warshall algorithm with basic case."""
        dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(self.graph)
        vertices = self.graph.get_vertices()
        vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}
        index_to_vertex = {i: vertex for i, vertex in enumerate(vertices)}
        
        # Check A to E path
        start_idx, end_idx = vertex_to_index['A'], vertex_to_index['E']
        self.assertEqual(dist_matrix[start_idx][end_idx], 7)
        
        path = ShortestPathFinder.reconstruct_floyd_path(
            next_matrix, vertex_to_index, index_to_vertex, 'A', 'E')
        self.assertEqual(path, ['A', 'B', 'E'])
    
    def test_floyd_warshall_all_pairs(self):
        """Test Floyd-Warshall algorithm for all pairs."""
        dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(self.graph)
        vertices = self.graph.get_vertices()
        vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}
        
        # Check some known distances
        a_idx, b_idx = vertex_to_index['A'], vertex_to_index['B']
        a_idx, c_idx = vertex_to_index['A'], vertex_to_index['C']
        a_idx, d_idx = vertex_to_index['A'], vertex_to_index['D']
        a_idx, e_idx = vertex_to_index['A'], vertex_to_index['E']
        
        self.assertEqual(dist_matrix[a_idx][b_idx], 4)  # A -> B
        self.assertEqual(dist_matrix[a_idx][c_idx], 2)  # A -> C
        self.assertEqual(dist_matrix[a_idx][d_idx], 9)  # A -> B -> D
        self.assertEqual(dist_matrix[a_idx][e_idx], 7)  # A -> B -> E
    
    def test_reconstruct_path(self):
        """Test path reconstruction."""
        # Test with valid path
        previous = {'A': None, 'B': 'A', 'C': 'A', 'D': 'B', 'E': 'B'}
        path = ShortestPathFinder.reconstruct_path(previous, 'A', 'E')
        self.assertEqual(path, ['A', 'B', 'E'])
        
        # Test with no path
        previous = {'A': None, 'B': None, 'C': None}
        path = ShortestPathFinder.reconstruct_path(previous, 'A', 'C')
        self.assertEqual(path, [])
        
        # Test same start and end
        previous = {'A': None, 'B': 'A'}
        path = ShortestPathFinder.reconstruct_path(previous, 'A', 'A')
        self.assertEqual(path, ['A'])


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and special scenarios."""
    
    def test_empty_graph(self):
        """Test algorithms with empty graph."""
        empty_graph = Graph()
        
        # Dijkstra
        distances, previous = ShortestPathFinder.dijkstra(empty_graph, 'A', 'B')
        self.assertEqual(distances, {})
        
        # Bellman-Ford
        distances, previous = ShortestPathFinder.bellman_ford(empty_graph, 'A')
        self.assertEqual(distances, {})
        
        # Floyd-Warshall
        dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(empty_graph)
        self.assertEqual(dist_matrix.shape, (0, 0))
    
    def test_single_vertex(self):
        """Test algorithms with single vertex graph."""
        single_graph = Graph()
        single_graph.add_vertex('A')
        
        # Dijkstra
        distances, previous = ShortestPathFinder.dijkstra(single_graph, 'A', 'A')
        self.assertEqual(distances['A'], 0)
        
        # Bellman-Ford
        distances, previous = ShortestPathFinder.bellman_ford(single_graph, 'A')
        self.assertEqual(distances['A'], 0)
        
        # Floyd-Warshall
        dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(single_graph)
        self.assertEqual(dist_matrix[0][0], 0)
    
    def test_disconnected_graph(self):
        """Test algorithms with disconnected graph."""
        disconnected_graph = Graph()
        disconnected_graph.add_edge('A', 'B', 1)
        disconnected_graph.add_edge('C', 'D', 1)
        
        # Dijkstra
        distances, previous = ShortestPathFinder.dijkstra(disconnected_graph, 'A', 'C')
        self.assertEqual(distances['C'], float('infinity'))
        
        # Bellman-Ford
        distances, previous = ShortestPathFinder.bellman_ford(disconnected_graph, 'A')
        self.assertEqual(distances['C'], float('infinity'))
        
        # Floyd-Warshall
        dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(disconnected_graph)
        vertices = disconnected_graph.get_vertices()
        vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}
        a_idx, c_idx = vertex_to_index['A'], vertex_to_index['C']
        self.assertTrue(np.isinf(dist_matrix[a_idx][c_idx]))


def run_performance_test():
    """Run a simple performance test."""
    print("\n=== Performance Test ===")
    
    # Create a larger graph for performance testing
    large_graph = Graph()
    n_vertices = 100
    
    # Create a grid-like structure
    for i in range(n_vertices):
        for j in range(n_vertices):
            vertex = f"{i},{j}"
            if i < n_vertices - 1:
                large_graph.add_edge(f"{i},{j}", f"{i+1},{j}", 1)
            if j < n_vertices - 1:
                large_graph.add_edge(f"{i},{j}", f"{i},{j+1}", 1)
    
    print(f"Created graph with {len(large_graph.get_vertices())} vertices")
    
    # Test Dijkstra performance
    import time
    start_time = time.time()
    distances, previous = ShortestPathFinder.dijkstra(large_graph, "0,0", "99,99")
    dijkstra_time = time.time() - start_time
    print(f"Dijkstra time: {dijkstra_time:.4f} seconds")
    
    # Test Bellman-Ford performance
    start_time = time.time()
    distances, previous = ShortestPathFinder.bellman_ford(large_graph, "0,0")
    bellman_time = time.time() - start_time
    print(f"Bellman-Ford time: {bellman_time:.4f} seconds")
    
    # Test Floyd-Warshall performance
    start_time = time.time()
    dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(large_graph)
    floyd_time = time.time() - start_time
    print(f"Floyd-Warshall time: {floyd_time:.4f} seconds")


if __name__ == '__main__':
    # Run unit tests
    unittest.main(verbosity=2, exit=False)
    
    # Run performance test
    run_performance_test()
