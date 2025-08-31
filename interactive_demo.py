"""
Interactive Demo for Graph Shortest Path Algorithms

This script provides an interactive command-line interface for experimenting
with the shortest path algorithms.
"""

from graph_shortest_path import Graph, ShortestPathFinder, GraphVisualizer


def print_menu():
    """Print the main menu."""
    print("\n" + "="*50)
    print("GRAPH SHORTEST PATH ALGORITHMS - INTERACTIVE DEMO")
    print("="*50)
    print("1. Create a new graph")
    print("2. Add vertices and edges")
    print("3. Find shortest path (Dijkstra)")
    print("4. Find shortest path (Bellman-Ford)")
    print("5. Find all-pairs shortest paths (Floyd-Warshall)")
    print("6. Visualize graph")
    print("7. Show graph information")
    print("8. Load example graph")
    print("9. Exit")
    print("="*50)


def create_example_graph():
    """Create and return an example graph."""
    graph = Graph()
    edges = [
        ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
        ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('B', 'E', 3)
    ]
    
    for from_vertex, to_vertex, weight in edges:
        graph.add_edge(from_vertex, to_vertex, weight)
    
    return graph


def add_vertices_and_edges(graph):
    """Interactive function to add vertices and edges."""
    print("\n--- Adding Vertices and Edges ---")
    
    while True:
        print("\nCurrent graph:")
        show_graph_info(graph)
        
        print("\nOptions:")
        print("1. Add vertex")
        print("2. Add edge")
        print("3. Back to main menu")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            vertex = input("Enter vertex name: ").strip()
            if vertex:
                graph.add_vertex(vertex)
                print(f"Added vertex: {vertex}")
            else:
                print("Invalid vertex name!")
        
        elif choice == '2':
            from_vertex = input("Enter source vertex: ").strip()
            to_vertex = input("Enter destination vertex: ").strip()
            try:
                weight = float(input("Enter edge weight: ").strip())
                graph.add_edge(from_vertex, to_vertex, weight)
                print(f"Added edge: {from_vertex} -> {to_vertex} (weight: {weight})")
            except ValueError:
                print("Invalid weight! Please enter a number.")
        
        elif choice == '3':
            break
        
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")


def find_shortest_path_dijkstra(graph):
    """Find shortest path using Dijkstra's algorithm."""
    print("\n--- Dijkstra's Algorithm ---")
    
    if not graph.get_vertices():
        print("Graph is empty! Please add some vertices and edges first.")
        return
    
    print("Available vertices:", ", ".join(graph.get_vertices()))
    start = input("Enter start vertex: ").strip()
    end = input("Enter end vertex: ").strip()
    
    if start not in graph.get_vertices() or end not in graph.get_vertices():
        print("Invalid vertices!")
        return
    
    try:
        distances, previous = ShortestPathFinder.dijkstra(graph, start, end)
        
        if distances[end] != float('infinity'):
            path = ShortestPathFinder.reconstruct_path(previous, start, end)
            print(f"\nShortest path from {start} to {end}:")
            print(f"Path: {' -> '.join(path)}")
            print(f"Distance: {distances[end]}")
            
            # Show all distances from start
            print(f"\nAll distances from {start}:")
            for vertex in sorted(graph.get_vertices()):
                if distances[vertex] == float('infinity'):
                    print(f"  {vertex}: ∞ (unreachable)")
                else:
                    print(f"  {vertex}: {distances[vertex]}")
            
            # Ask if user wants to visualize
            visualize = input("\nVisualize the path? (y/n): ").strip().lower()
            if visualize == 'y':
                GraphVisualizer.visualize_graph(graph, path, f"Dijkstra: {start} to {end}")
        
        else:
            print(f"No path exists from {start} to {end}")
    
    except Exception as e:
        print(f"Error: {e}")


def find_shortest_path_bellman_ford(graph):
    """Find shortest path using Bellman-Ford algorithm."""
    print("\n--- Bellman-Ford Algorithm ---")
    
    if not graph.get_vertices():
        print("Graph is empty! Please add some vertices and edges first.")
        return
    
    print("Available vertices:", ", ".join(graph.get_vertices()))
    start = input("Enter start vertex: ").strip()
    end = input("Enter end vertex: ").strip()
    
    if start not in graph.get_vertices() or end not in graph.get_vertices():
        print("Invalid vertices!")
        return
    
    try:
        distances, previous = ShortestPathFinder.bellman_ford(graph, start)
        
        if distances is None:
            print("Negative cycle detected!")
            return
        
        if distances[end] != float('infinity'):
            path = ShortestPathFinder.reconstruct_path(previous, start, end)
            print(f"\nShortest path from {start} to {end}:")
            print(f"Path: {' -> '.join(path)}")
            print(f"Distance: {distances[end]}")
            
            # Show all distances from start
            print(f"\nAll distances from {start}:")
            for vertex in sorted(graph.get_vertices()):
                if distances[vertex] == float('infinity'):
                    print(f"  {vertex}: ∞ (unreachable)")
                else:
                    print(f"  {vertex}: {distances[vertex]}")
            
            # Ask if user wants to visualize
            visualize = input("\nVisualize the path? (y/n): ").strip().lower()
            if visualize == 'y':
                GraphVisualizer.visualize_graph(graph, path, f"Bellman-Ford: {start} to {end}")
        
        else:
            print(f"No path exists from {start} to {end}")
    
    except Exception as e:
        print(f"Error: {e}")


def find_all_pairs_shortest_paths(graph):
    """Find all-pairs shortest paths using Floyd-Warshall algorithm."""
    print("\n--- Floyd-Warshall Algorithm ---")
    
    if not graph.get_vertices():
        print("Graph is empty! Please add some vertices and edges first.")
        return
    
    try:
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
        
        # Ask for specific path
        print(f"\nAvailable vertices: {', '.join(vertices)}")
        start = input("Enter start vertex for specific path (or press Enter to skip): ").strip()
        end = input("Enter end vertex for specific path (or press Enter to skip): ").strip()
        
        if start and end and start in vertices and end in vertices:
            if dist_matrix[vertex_to_index[start]][vertex_to_index[end]] != float('inf'):
                path = ShortestPathFinder.reconstruct_floyd_path(
                    next_matrix, vertex_to_index, index_to_vertex, start, end)
                distance = dist_matrix[vertex_to_index[start]][vertex_to_index[end]]
                print(f"\nShortest path from {start} to {end}:")
                print(f"Path: {' -> '.join(path)}")
                print(f"Distance: {distance}")
                
                # Ask if user wants to visualize
                visualize = input("\nVisualize the path? (y/n): ").strip().lower()
                if visualize == 'y':
                    GraphVisualizer.visualize_graph(graph, path, f"Floyd-Warshall: {start} to {end}")
            else:
                print(f"No path exists from {start} to {end}")
    
    except Exception as e:
        print(f"Error: {e}")


def visualize_graph(graph):
    """Visualize the graph."""
    print("\n--- Graph Visualization ---")
    
    if not graph.get_vertices():
        print("Graph is empty! Please add some vertices and edges first.")
        return
    
    try:
        GraphVisualizer.visualize_graph(graph, title="Interactive Graph")
        print("Graph visualization displayed!")
    except Exception as e:
        print(f"Error visualizing graph: {e}")


def show_graph_info(graph):
    """Show information about the current graph."""
    vertices = graph.get_vertices()
    edges = []
    
    for vertex in vertices:
        for neighbor, weight in graph.get_neighbors(vertex).items():
            edges.append((vertex, neighbor, weight))
    
    print(f"Vertices ({len(vertices)}): {', '.join(vertices) if vertices else 'None'}")
    print(f"Edges ({len(edges)}):")
    
    if edges:
        for from_vertex, to_vertex, weight in edges:
            print(f"  {from_vertex} -> {to_vertex} (weight: {weight})")
    else:
        print("  None")


def main():
    """Main interactive loop."""
    graph = Graph()
    
    print("Welcome to the Graph Shortest Path Algorithms Interactive Demo!")
    print("This demo allows you to experiment with different shortest path algorithms.")
    
    while True:
        print_menu()
        
        try:
            choice = input("\nEnter your choice (1-9): ").strip()
            
            if choice == '1':
                graph = Graph()
                print("New empty graph created!")
            
            elif choice == '2':
                add_vertices_and_edges(graph)
            
            elif choice == '3':
                find_shortest_path_dijkstra(graph)
            
            elif choice == '4':
                find_shortest_path_bellman_ford(graph)
            
            elif choice == '5':
                find_all_pairs_shortest_paths(graph)
            
            elif choice == '6':
                visualize_graph(graph)
            
            elif choice == '7':
                print("\n--- Graph Information ---")
                show_graph_info(graph)
            
            elif choice == '8':
                graph = create_example_graph()
                print("Example graph loaded!")
                print("This graph contains vertices A, B, C, D, E with various weighted edges.")
                show_graph_info(graph)
            
            elif choice == '9':
                print("\nThank you for using the Graph Shortest Path Algorithms Demo!")
                print("Goodbye!")
                break
            
            else:
                print("Invalid choice! Please enter a number between 1 and 9.")
        
        except KeyboardInterrupt:
            print("\n\nDemo interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Please try again.")


if __name__ == "__main__":
    main()
