"""
Simple Shortest Path Finder

This script allows users to select two nodes and find the shortest path
between them using Dijkstra's algorithm.
"""

from graph_shortest_path import Graph, ShortestPathFinder


def create_sample_graph():
    """Create a sample graph for demonstration."""
    graph = Graph()
    
    # Add edges (from, to, weight)
    edges = [
        ('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
        ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('B', 'E', 3),
        ('A', 'D', 9), ('D', 'F', 6), ('E', 'F', 4), ('F', 'G', 3),
        ('G', 'H', 2), ('H', 'I', 5), ('I', 'J', 1), ('J', 'K', 7)
    ]
    
    for from_vertex, to_vertex, weight in edges:
        graph.add_edge(from_vertex, to_vertex, weight)
    
    return graph


def display_graph_info(graph):
    """Display information about the available nodes and edges."""
    vertices = graph.get_vertices()
    edges = []
    
    for vertex in vertices:
        for neighbor, weight in graph.get_neighbors(vertex).items():
            edges.append((vertex, neighbor, weight))
    
    print(f"\n📊 Graph Information:")
    print(f"   Nodes ({len(vertices)}): {', '.join(sorted(vertices))}")
    print(f"   Edges ({len(edges)}):")
    
    for from_vertex, to_vertex, weight in edges:
        print(f"     {from_vertex} → {to_vertex} (weight: {weight})")


def get_user_selection(graph):
    """Get start and end nodes from user."""
    vertices = sorted(graph.get_vertices())
    
    print(f"\n🎯 Available nodes: {', '.join(vertices)}")
    
    while True:
        start = input("\nEnter START node: ").strip().upper()
        if start in vertices:
            break
        else:
            print(f"❌ Invalid node '{start}'. Please choose from: {', '.join(vertices)}")
    
    while True:
        end = input("Enter END node: ").strip().upper()
        if end in vertices:
            break
        else:
            print(f"❌ Invalid node '{end}'. Please choose from: {', '.join(vertices)}")
    
    return start, end


def find_shortest_path(graph, start, end):
    """Find shortest path using Dijkstra's algorithm."""
    print(f"\n🔍 Finding shortest path from {start} to {end}...")
    
    # Use Dijkstra's algorithm
    distances, previous = ShortestPathFinder.dijkstra(graph, start, end)
    
    if distances[end] == float('infinity'):
        print(f"❌ No path exists from {start} to {end}")
        return None, None
    
    # Reconstruct the path
    path = ShortestPathFinder.reconstruct_path(previous, start, end)
    
    return distances[end], path


def display_results(start, end, distance, path):
    """Display the results in a nice format."""
    print(f"\n✅ RESULTS:")
    print(f"   Start: {start}")
    print(f"   End: {end}")
    print(f"   Shortest Distance: {distance}")
    print(f"   Path: {' → '.join(path)}")
    
    # Show step-by-step path with distances
    print(f"\n📋 Step-by-step breakdown:")
    total_distance = 0
    for i in range(len(path) - 1):
        current = path[i]
        next_node = path[i + 1]
        edge_weight = graph.get_neighbors(current)[next_node]
        total_distance += edge_weight
        print(f"   {current} → {next_node} (distance: {edge_weight})")
    
    print(f"   Total distance: {total_distance}")


def main():
    """Main function."""
    global graph
    
    print("=" * 60)
    print("🚀 SIMPLE SHORTEST PATH FINDER")
    print("=" * 60)
    print("This program finds the shortest path between two nodes")
    print("using Dijkstra's algorithm.")
    
    # Create the graph
    graph = create_sample_graph()
    
    # Display graph information
    display_graph_info(graph)
    
    while True:
        # Get user selection
        start, end = get_user_selection(graph)
        
        # Find shortest path
        distance, path = find_shortest_path(graph, start, end)
        
        if distance is not None:
            # Display results
            display_results(start, end, distance, path)
        
        # Ask if user wants to continue
        print(f"\n" + "=" * 60)
        choice = input("Try another path? (y/n): ").strip().lower()
        if choice not in ['y', 'yes']:
            break
    
    print("\n👋 Thank you for using the Shortest Path Finder!")


if __name__ == "__main__":
    main()
