"""
Graph Shortest Path Algorithms

This module provides implementations of various shortest path algorithms:
- Dijkstra's Algorithm (for graphs with non-negative weights)
- Bellman-Ford Algorithm (for graphs with negative weights)
- Floyd-Warshall Algorithm (for all-pairs shortest paths)
"""

import heapq
from typing import Dict, List, Tuple, Optional, Union
import networkx as nx
import matplotlib.pyplot as plt
import numpy as np


class Graph:
    """A simple graph implementation for shortest path algorithms."""
    
    def __init__(self):
        self.vertices = set()
        self.edges = {}  # {vertex: {neighbor: weight}}
    
    def add_vertex(self, vertex):
        """Add a vertex to the graph."""
        self.vertices.add(vertex)
        if vertex not in self.edges:
            self.edges[vertex] = {}
    
    def add_edge(self, from_vertex, to_vertex, weight):
        """Add a weighted edge from from_vertex to to_vertex."""
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)
        self.edges[from_vertex][to_vertex] = weight
    
    def get_neighbors(self, vertex):
        """Get all neighbors of a vertex with their edge weights."""
        return self.edges.get(vertex, {})
    
    def get_vertices(self):
        """Get all vertices in the graph."""
        return list(self.vertices)


class ShortestPathFinder:
    """Class containing various shortest path algorithms."""
    
    @staticmethod
    def dijkstra(graph: Graph, start: str, end: str = None) -> Tuple[Dict, Dict]:
        """
        Dijkstra's algorithm for finding shortest paths from a start vertex.
        
        Args:
            graph: The graph to search
            start: Starting vertex
            end: Optional end vertex (if None, finds paths to all vertices)
            
        Returns:
            Tuple of (distances, previous_vertices)
        """
        distances = {vertex: float('infinity') for vertex in graph.get_vertices()}
        distances[start] = 0
        previous = {vertex: None for vertex in graph.get_vertices()}
        
        # Priority queue: (distance, vertex)
        pq = [(0, start)]
        visited = set()
        
        while pq:
            current_distance, current_vertex = heapq.heappop(pq)
            
            if current_vertex in visited:
                continue
                
            visited.add(current_vertex)
            
            # Early termination if we found the target
            if end and current_vertex == end:
                break
            
            # Check all neighbors
            for neighbor, weight in graph.get_neighbors(current_vertex).items():
                if neighbor in visited:
                    continue
                    
                distance = current_distance + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_vertex
                    heapq.heappush(pq, (distance, neighbor))
        
        return distances, previous
    
    @staticmethod
    def bellman_ford(graph: Graph, start: str) -> Tuple[Dict, Dict]:
        """
        Bellman-Ford algorithm for finding shortest paths with negative weights.
        
        Args:
            graph: The graph to search
            start: Starting vertex
            
        Returns:
            Tuple of (distances, previous_vertices) or None if negative cycle detected
        """
        vertices = graph.get_vertices()
        distances = {vertex: float('infinity') for vertex in vertices}
        distances[start] = 0
        previous = {vertex: None for vertex in vertices}
        
        # Relax edges |V| - 1 times
        for _ in range(len(vertices) - 1):
            for vertex in vertices:
                for neighbor, weight in graph.get_neighbors(vertex).items():
                    if distances[vertex] + weight < distances[neighbor]:
                        distances[neighbor] = distances[vertex] + weight
                        previous[neighbor] = vertex
        
        # Check for negative cycles
        for vertex in vertices:
            for neighbor, weight in graph.get_neighbors(vertex).items():
                if distances[vertex] + weight < distances[neighbor]:
                    return None, None  # Negative cycle detected
        
        return distances, previous
    
    @staticmethod
    def floyd_warshall(graph: Graph) -> Tuple[np.ndarray, np.ndarray]:
        """
        Floyd-Warshall algorithm for all-pairs shortest paths.
        
        Args:
            graph: The graph to search
            
        Returns:
            Tuple of (distance_matrix, next_matrix)
        """
        vertices = graph.get_vertices()
        n = len(vertices)
        vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}
        
        # Initialize distance and next matrices
        dist = np.full((n, n), np.inf)
        next_vertex = np.full((n, n), -1, dtype=int)
        
        # Set diagonal to 0
        for i in range(n):
            dist[i][i] = 0
            next_vertex[i][i] = i
        
        # Set direct edges
        for vertex in vertices:
            for neighbor, weight in graph.get_neighbors(vertex).items():
                i, j = vertex_to_index[vertex], vertex_to_index[neighbor]
                dist[i][j] = weight
                next_vertex[i][j] = j
        
        # Floyd-Warshall algorithm
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        next_vertex[i][j] = next_vertex[i][k]
        
        return dist, next_vertex
    
    @staticmethod
    def reconstruct_path(previous: Dict, start: str, end: str) -> List[str]:
        """
        Reconstruct the shortest path from previous vertices dictionary.
        
        Args:
            previous: Dictionary mapping vertices to their previous vertex
            start: Starting vertex
            end: Ending vertex
            
        Returns:
            List of vertices representing the shortest path
        """
        if previous[end] is None and start != end:
            return []  # No path exists
        
        path = []
        current = end
        while current is not None:
            path.append(current)
            current = previous[current]
        
        path.reverse()
        return path
    
    @staticmethod
    def reconstruct_floyd_path(next_matrix: np.ndarray, vertex_to_index: Dict, 
                              index_to_vertex: Dict, start: str, end: str) -> List[str]:
        """
        Reconstruct path from Floyd-Warshall next matrix.
        
        Args:
            next_matrix: Next vertex matrix from Floyd-Warshall
            vertex_to_index: Mapping from vertex to matrix index
            index_to_vertex: Mapping from matrix index to vertex
            start: Starting vertex
            end: Ending vertex
            
        Returns:
            List of vertices representing the shortest path
        """
        if next_matrix[vertex_to_index[start]][vertex_to_index[end]] == -1:
            return []  # No path exists
        
        path = [start]
        current = start
        
        while current != end:
            current_idx = vertex_to_index[current]
            next_idx = next_matrix[current_idx][vertex_to_index[end]]
            current = index_to_vertex[next_idx]
            path.append(current)
        
        return path


class GraphVisualizer:
    """Class for visualizing graphs and shortest paths."""
    
    @staticmethod
    def visualize_graph(graph: Graph, path: List[str] = None, 
                       title: str = "Graph Visualization"):
        """
        Visualize the graph using NetworkX and matplotlib.
        
        Args:
            graph: The graph to visualize
            path: Optional list of vertices representing a path to highlight
            title: Title for the plot
        """
        G = nx.DiGraph()
        
        # Add edges
        for vertex in graph.get_vertices():
            for neighbor, weight in graph.get_neighbors(vertex).items():
                G.add_edge(vertex, neighbor, weight=weight)
        
        # Create the plot
        plt.figure(figsize=(10, 8))
        pos = nx.spring_layout(G, k=1, iterations=50)
        
        # Draw the graph
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                              node_size=700, alpha=0.8)
        nx.draw_networkx_edges(G, pos, edge_color='gray', 
                              arrows=True, arrowsize=20, alpha=0.6)
        
        # Draw edge labels
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
        
        # Draw node labels
        nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
        
        # Highlight path if provided
        if path:
            path_edges = list(zip(path[:-1], path[1:]))
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, 
                                  edge_color='red', width=3, arrows=True)
            nx.draw_networkx_nodes(G, pos, nodelist=path, 
                                  node_color='red', node_size=700)
        
        plt.title(title, fontsize=16, fontweight='bold')
        plt.axis('off')
        plt.tight_layout()
        plt.show()


def create_example_graph() -> Graph:
    """Create an example graph for demonstration."""
    graph = Graph()
    
    # Add edges (from, to, weight)
    edges = [
        ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
        ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('B', 'E', 3)
    ]
    
    for from_vertex, to_vertex, weight in edges:
        graph.add_edge(from_vertex, to_vertex, weight)
    
    return graph


def main():
    """Main function to demonstrate the shortest path algorithms."""
    print("=== Graph Shortest Path Algorithms ===\n")
    
    # Create example graph
    graph = create_example_graph()
    print("Graph created with vertices:", graph.get_vertices())
    print("Edges:", [(v, n, w) for v in graph.get_vertices() 
                     for n, w in graph.get_neighbors(v).items()])
    print()
    
    # Visualize the graph
    print("Visualizing the graph...")
    GraphVisualizer.visualize_graph(graph, title="Example Graph")
    
    # Test Dijkstra's algorithm
    print("\n=== Dijkstra's Algorithm ===")
    start, end = 'A', 'E'
    distances, previous = ShortestPathFinder.dijkstra(graph, start, end)
    
    if distances[end] != float('infinity'):
        path = ShortestPathFinder.reconstruct_path(previous, start, end)
        print(f"Shortest path from {start} to {end}: {' -> '.join(path)}")
        print(f"Distance: {distances[end]}")
        
        # Visualize the shortest path
        GraphVisualizer.visualize_graph(graph, path, 
                                       f"Shortest Path from {start} to {end} (Dijkstra)")
    else:
        print(f"No path exists from {start} to {end}")
    
    # Test Bellman-Ford algorithm
    print("\n=== Bellman-Ford Algorithm ===")
    distances_bf, previous_bf = ShortestPathFinder.bellman_ford(graph, start)
    
    if distances_bf and distances_bf[end] != float('infinity'):
        path_bf = ShortestPathFinder.reconstruct_path(previous_bf, start, end)
        print(f"Shortest path from {start} to {end}: {' -> '.join(path_bf)}")
        print(f"Distance: {distances_bf[end]}")
    else:
        print("Negative cycle detected or no path exists")
    
    # Test Floyd-Warshall algorithm
    print("\n=== Floyd-Warshall Algorithm ===")
    dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(graph)
    vertices = graph.get_vertices()
    vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}
    index_to_vertex = {i: vertex for i, vertex in enumerate(vertices)}
    
    start_idx, end_idx = vertex_to_index[start], vertex_to_index[end]
    if dist_matrix[start_idx][end_idx] != np.inf:
        path_fw = ShortestPathFinder.reconstruct_floyd_path(
            next_matrix, vertex_to_index, index_to_vertex, start, end)
        print(f"Shortest path from {start} to {end}: {' -> '.join(path_fw)}")
        print(f"Distance: {dist_matrix[start_idx][end_idx]}")
    else:
        print(f"No path exists from {start} to {end}")
    
    # Show all-pairs shortest distances
    print("\nAll-pairs shortest distances:")
    print("    " + " ".join(f"{v:>4}" for v in vertices))
    for i, vertex in enumerate(vertices):
        row = f"{vertex:>2} "
        for j in range(len(vertices)):
            if dist_matrix[i][j] == np.inf:
                row += "  ∞ "
            else:
                row += f"{dist_matrix[i][j]:>4.0f} "
        print(row)


if __name__ == "__main__":
    main()
