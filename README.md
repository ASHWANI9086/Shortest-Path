# Graph Shortest Path Algorithms

A comprehensive Python project implementing various shortest path algorithms for weighted directed graphs. This project provides clean, well-documented implementations of Dijkstra's, Bellman-Ford, and Floyd-Warshall algorithms with visualization capabilities.

## Features

- **Multiple Algorithms**: Implementation of three major shortest path algorithms
  - **Dijkstra's Algorithm**: For graphs with non-negative edge weights
  - **Bellman-Ford Algorithm**: For graphs with negative edge weights (detects negative cycles)
  - **Floyd-Warshall Algorithm**: For all-pairs shortest paths

- **Graph Visualization**: Interactive graph visualization using NetworkX and matplotlib
  - Visualize graph structure with weighted edges
  - Highlight shortest paths
  - Customizable node and edge styling

- **Comprehensive Testing**: Extensive unit tests covering edge cases and performance
  - Algorithm correctness verification
  - Edge case handling (empty graphs, disconnected components, etc.)
  - Performance benchmarking

- **Real-world Examples**: Practical examples demonstrating various use cases
  - Road network routing
  - Algorithm comparison
  - Negative weight handling

## Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install networkx matplotlib numpy pytest
   ```

## Usage

### Basic Usage

```python
from graph_shortest_path import Graph, ShortestPathFinder, GraphVisualizer

# Create a graph
graph = Graph()
graph.add_edge('A', 'B', 4)
graph.add_edge('A', 'C', 2)
graph.add_edge('B', 'C', 1)
graph.add_edge('B', 'D', 5)

# Find shortest path using Dijkstra's algorithm
distances, previous = ShortestPathFinder.dijkstra(graph, 'A', 'D')
path = ShortestPathFinder.reconstruct_path(previous, 'A', 'D')
print(f"Shortest path: {' -> '.join(path)}")
print(f"Distance: {distances['D']}")

# Visualize the graph and path
GraphVisualizer.visualize_graph(graph, path, "Shortest Path")
```

### Running Examples

```bash
# Run the main demonstration
python graph_shortest_path.py

# Run comprehensive examples
python examples.py

# Run unit tests
python test_shortest_path.py
```

### Algorithm Comparison

| Algorithm | Use Case | Time Complexity | Space Complexity | Handles Negative Weights |
|-----------|----------|-----------------|------------------|-------------------------|
| Dijkstra's | Single-source, non-negative weights | O((V + E) log V) | O(V) | ❌ |
| Bellman-Ford | Single-source, negative weights | O(VE) | O(V) | ✅ |
| Floyd-Warshall | All-pairs shortest paths | O(V³) | O(V²) | ✅ |

## Project Structure

```
├── graph_shortest_path.py    # Main implementation
├── test_shortest_path.py     # Unit tests
├── examples.py              # Usage examples
├── requirements.txt         # Dependencies
└── README.md               # This file
```

## Key Classes

### Graph
Simple graph implementation with adjacency list representation.

```python
graph = Graph()
graph.add_vertex('A')
graph.add_edge('A', 'B', 5)  # from, to, weight
```

### ShortestPathFinder
Static class containing all shortest path algorithms.

```python
# Dijkstra's algorithm
distances, previous = ShortestPathFinder.dijkstra(graph, start, end)

# Bellman-Ford algorithm
distances, previous = ShortestPathFinder.bellman_ford(graph, start)

# Floyd-Warshall algorithm
dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(graph)
```

### GraphVisualizer
Visualization utilities using NetworkX and matplotlib.

```python
GraphVisualizer.visualize_graph(graph, path, title)
```

## Examples

### Example 1: Basic Shortest Path
```python
# Create a simple graph
graph = Graph()
edges = [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5)]
for from_v, to_v, weight in edges:
    graph.add_edge(from_v, to_v, weight)

# Find shortest path from A to D
distances, previous = ShortestPathFinder.dijkstra(graph, 'A', 'D')
path = ShortestPathFinder.reconstruct_path(previous, 'A', 'D')
# Result: ['A', 'B', 'D'] with distance 9
```

### Example 2: Negative Weights
```python
# Graph with negative weights
graph = Graph()
graph.add_edge('A', 'B', 4)
graph.add_edge('B', 'C', -2)  # Negative weight
graph.add_edge('C', 'D', 3)

# Use Bellman-Ford for negative weights
distances, previous = ShortestPathFinder.bellman_ford(graph, 'A')
```

### Example 3: All-Pairs Shortest Paths
```python
# Find shortest paths between all pairs
dist_matrix, next_matrix = ShortestPathFinder.floyd_warshall(graph)

# Get path from A to D
vertices = graph.get_vertices()
vertex_to_index = {v: i for i, v in enumerate(vertices)}
path = ShortestPathFinder.reconstruct_floyd_path(
    next_matrix, vertex_to_index, {i: v for i, v in enumerate(vertices)}, 'A', 'D')
```

## Testing

Run the comprehensive test suite:

```bash
python test_shortest_path.py
```

The tests cover:
- Basic algorithm functionality
- Edge cases (empty graphs, single vertices, disconnected components)
- Negative weight handling
- Negative cycle detection
- Path reconstruction
- Performance benchmarking

## Performance

The project includes performance testing for large graphs. Typical results on a modern machine:

- **Dijkstra's**: ~0.1s for 10,000 vertices
- **Bellman-Ford**: ~1.0s for 10,000 vertices  
- **Floyd-Warshall**: ~10.0s for 100 vertices (O(V³) complexity)

## Contributing

Feel free to contribute by:
- Adding new algorithms
- Improving documentation
- Adding more test cases
- Optimizing performance
- Adding new visualization features

## License

This project is open source and available under the MIT License.

## Acknowledgments

- NetworkX library for graph operations
- Matplotlib for visualization
- NumPy for efficient matrix operations
