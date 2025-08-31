"""
Example usage of the shortest path algorithms.

This module provides various examples demonstrating how to use the
shortest path algorithms for different scenarios.
"""

from graph_shortest_path import Graph, ShortestPathFinder, GraphVisualizer


def example_1_basic_usage():
    """Example 1: Basic usage with a simple graph."""
    print("=== Example 1: Basic Usage ===\n")
    
    # Create a simple graph
    graph = Graph()
    edges = [
        ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
        ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('B', 'E', 3)
    ]
    
    for from_vertex, to_vertex, weight in edges:
        graph.add_edge(from_vertex, to_vertex, weight)
    
    print("Graph created with edges:")
    for from_vertex, to_vertex, weight in edges:
        print(f"  {from_vertex} -> {to_vertex} (weight: {weight})")
    
    # Find shortest path using Dijkstra's algorithm
    start, end = 'A', 'E'
    distances, previous = ShortestPathFinder.dijkstra(graph, start, end)
    
    if distances[end] != float('infinity'):
        path = ShortestPathFinder.reconstruct_path(previous, start, end)
        print(f"\nShortest path from {start} to {end}: {' -> '.join(path)}")
        print(f"Total distance: {distances[end]}")
    else:
        print(f"\nNo path exists from {start} to {end}")
    
    # Visualize the graph and path
    GraphVisualizer.visualize_graph(graph, path, f"Shortest Path: {start} to {end}")


def example_2_negative_weights():
    """Example 2: Graph with negative weights using Bellman-Ford."""
    print("\n=== Example 2: Negative Weights (Bellman-Ford) ===\n")
    
    # Create a graph with negative weights
    graph = Graph()
    edges = [
        ('A', 'B', 4), ('B', 'C', -2), ('C', 'D', 3), ('A', 'D', 8),
        ('B', 'E', 5), ('E', 'F', -1), ('F', 'D', 2)
    ]
    
    for from_vertex, to_vertex, weight in edges:
        graph.add_edge(from_vertex, to_vertex, weight)
    
    print("Graph with negative weights:")
    for from_vertex, to_vertex, weight in edges:
        print(f"  {from_vertex} -> {to_vertex} (weight: {weight})")
    
    # Use Bellman-Ford for negative weights
    start = 'A'
    distances, previous = ShortestPathFinder.bellman_ford(graph, start)
    
    if distances:
        print(f"\nShortest distances from {start}:")
        for vertex in sorted(graph.get_vertices()):
            if distances[vertex] == float('infinity'):
                print(f"  {vertex}: ∞ (unreachable)")
            else:
                print(f"  {vertex}: {distances[vertex]}")
        
        # Show path to a specific vertex
        end = 'D'
        if distances[end] != float('infinity'):
            path = ShortestPathFinder.reconstruct_path(previous, start, end)
            print(f"\nShortest path from {start} to {end}: {' -> '.join(path)}")
            print(f"Total distance: {distances[end]}")
    else:
        print("Negative cycle detected!")
    
    # Visualize the graph
    GraphVisualizer.visualize_graph(graph, title="Graph with Negative Weights")


def example_3_all_pairs_shortest_paths():
    """Example 3: All-pairs shortest paths using Floyd-Warshall."""
    print("\n=== Example 3: All-Pairs Shortest Paths (Floyd-Warshall) ===\n")
    
    # Create a graph
    graph = Graph()
    edges = [
        ('A', 'B', 3), ('A', 'C', 8), ('A', 'E', -4),
        ('B', 'C', 1), ('B', 'D', 7),
        ('C', 'B', 4),
        ('D', 'A', 2), ('D', 'C', -5),
        ('E', 'D', 6)
    ]
    
    for from_vertex, to_vertex, weight in edges:
        graph.add_edge(from_vertex, to_vertex, weight)
    
    print("Graph for all-pairs shortest paths:")
    for from_vertex, to_vertex, weight in edges:
        print(f"  {from_vertex} -> {to_vertex} (weight: {weight})")
    
    # Use Floyd-Warshall for all-pairs shortest paths
    dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(graph)
    vertices = graph.get_vertices()
    vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}
    index_to_vertex = {i: vertex for i, vertex in enumerate(vertices)}
    
    print(f"\nAll-pairs shortest distances:")
    print("    " + " ".join(f"{v:>4}" for v in vertices))
    for i, vertex in enumerate(vertices):
        row = f"{vertex:>2} "
        for j in range(len(vertices)):
            if dist_matrix[i][j] == float('inf'):
                row += "  ∞ "
            else:
                row += f"{dist_matrix[i][j]:>4.0f} "
        print(row)
    
    # Show some specific paths
    paths_to_show = [('A', 'D'), ('B', 'E'), ('C', 'A')]
    for start, end in paths_to_show:
        if dist_matrix[vertex_to_index[start]][vertex_to_index[end]] != float('inf'):
            path = ShortestPathFinder.reconstruct_floyd_path(
                next_matrix, vertex_to_index, index_to_vertex, start, end)
            distance = dist_matrix[vertex_to_index[start]][vertex_to_index[end]]
            print(f"\nShortest path from {start} to {end}: {' -> '.join(path)} (distance: {distance})")
        else:
            print(f"\nNo path exists from {start} to {end}")


def example_4_road_network():
    """Example 4: Simulating a road network."""
    print("\n=== Example 4: Road Network Simulation ===\n")
    
    # Create a road network graph
    graph = Graph()
    roads = [
        ('Home', 'School', 5), ('Home', 'Work', 8), ('Home', 'Store', 3),
        ('School', 'Work', 4), ('School', 'Park', 2), ('School', 'Store', 6),
        ('Work', 'Park', 7), ('Work', 'Gym', 3), ('Work', 'Store', 2),
        ('Store', 'Gym', 4), ('Store', 'Park', 5),
        ('Park', 'Gym', 1)
    ]
    
    for from_place, to_place, distance in roads:
        graph.add_edge(from_place, to_place, distance)
    
    print("Road network with distances:")
    for from_place, to_place, distance in roads:
        print(f"  {from_place} -> {to_place} ({distance} km)")
    
    # Find shortest routes from Home to different destinations
    start = 'Home'
    destinations = ['Work', 'Gym', 'Park']
    
    print(f"\nShortest routes from {start}:")
    for destination in destinations:
        distances, previous = ShortestPathFinder.dijkstra(graph, start, destination)
        
        if distances[destination] != float('infinity'):
            path = ShortestPathFinder.reconstruct_path(previous, start, destination)
            print(f"\nTo {destination}:")
            print(f"  Route: {' -> '.join(path)}")
            print(f"  Distance: {distances[destination]} km")
        else:
            print(f"\nTo {destination}: No route available")
    
    # Visualize the road network
    GraphVisualizer.visualize_graph(graph, title="Road Network")


def example_5_comparison():
    """Example 5: Comparing different algorithms."""
    print("\n=== Example 5: Algorithm Comparison ===\n")
    
    # Create a test graph
    graph = Graph()
    edges = [
        ('A', 'B', 2), ('A', 'C', 4), ('B', 'C', 1), ('B', 'D', 7),
        ('C', 'D', 3), ('C', 'E', 5), ('D', 'E', 2), ('A', 'E', 10)
    ]
    
    for from_vertex, to_vertex, weight in edges:
        graph.add_edge(from_vertex, to_vertex, weight)
    
    start, end = 'A', 'E'
    
    print(f"Comparing algorithms for path from {start} to {end}:")
    
    # Dijkstra's algorithm
    distances_dijkstra, previous_dijkstra = ShortestPathFinder.dijkstra(graph, start, end)
    path_dijkstra = ShortestPathFinder.reconstruct_path(previous_dijkstra, start, end)
    
    # Bellman-Ford algorithm
    distances_bf, previous_bf = ShortestPathFinder.bellman_ford(graph, start)
    path_bf = ShortestPathFinder.reconstruct_path(previous_bf, start, end)
    
    # Floyd-Warshall algorithm
    dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(graph)
    vertices = graph.get_vertices()
    vertex_to_index = {vertex: i for i, vertex in enumerate(vertices)}
    index_to_vertex = {i: vertex for i, vertex in enumerate(vertices)}
    path_fw = ShortestPathFinder.reconstruct_floyd_path(
        next_matrix, vertex_to_index, index_to_vertex, start, end)
    
    print(f"\nDijkstra's Algorithm:")
    print(f"  Path: {' -> '.join(path_dijkstra)}")
    print(f"  Distance: {distances_dijkstra[end]}")
    
    print(f"\nBellman-Ford Algorithm:")
    print(f"  Path: {' -> '.join(path_bf)}")
    print(f"  Distance: {distances_bf[end]}")
    
    print(f"\nFloyd-Warshall Algorithm:")
    print(f"  Path: {' -> '.join(path_fw)}")
    print(f"  Distance: {dist_matrix[vertex_to_index[start]][vertex_to_index[end]]}")
    
    # Verify all algorithms give the same result
    assert distances_dijkstra[end] == distances_bf[end] == dist_matrix[vertex_to_index[start]][vertex_to_index[end]]
    assert path_dijkstra == path_bf == path_fw
    print(f"\n✓ All algorithms agree on the shortest path!")


def main():
    """Run all examples."""
    print("Graph Shortest Path Algorithms - Examples")
    print("=" * 50)
    
    try:
        example_1_basic_usage()
        example_2_negative_weights()
        example_3_all_pairs_shortest_paths()
        example_4_road_network()
        example_5_comparison()
        
        print("\n" + "=" * 50)
        print("All examples completed successfully!")
        
    except Exception as e:
        print(f"\nError running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
