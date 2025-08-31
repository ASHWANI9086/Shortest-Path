"""
Flask Web Application for Graph Shortest Path Visualization

A web-based interface for visualizing graphs and finding shortest paths
using Dijkstra's algorithm.
"""

from flask import Flask, render_template, request, jsonify
from graph_shortest_path import Graph, ShortestPathFinder
import json

app = Flask(__name__)

# Global graph instance
graph = Graph()

def create_sample_graph():
    """Create a sample graph for demonstration."""
    global graph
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

def get_graph_data():
    """Convert graph to JSON format for frontend."""
    vertices = graph.get_vertices()
    edges = []
    
    for vertex in vertices:
        for neighbor, weight in graph.get_neighbors(vertex).items():
            edges.append({
                'from': vertex,
                'to': neighbor,
                'weight': weight
            })
    
    return {
        'nodes': [{'id': v, 'label': v} for v in vertices],
        'edges': edges
    }

@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

@app.route('/api/graph')
def get_graph():
    """API endpoint to get graph data."""
    return jsonify(get_graph_data())

@app.route('/api/shortest-path', methods=['POST'])
def find_shortest_path():
    """API endpoint to find shortest path."""
    data = request.get_json()
    start = data.get('start')
    end = data.get('end')
    
    if not start or not end:
        return jsonify({'error': 'Start and end nodes are required'}), 400
    
    if start not in graph.get_vertices() or end not in graph.get_vertices():
        return jsonify({'error': 'Invalid nodes'}), 400
    
    # Use Dijkstra's algorithm
    distances, previous = ShortestPathFinder.dijkstra(graph, start, end)
    
    if distances[end] == float('infinity'):
        return jsonify({
            'error': f'No path exists from {start} to {end}'
        }), 404
    
    # Reconstruct the path
    path = ShortestPathFinder.reconstruct_path(previous, start, end)
    
    # Get path edges for visualization
    path_edges = []
    for i in range(len(path) - 1):
        current = path[i]
        next_node = path[i + 1]
        weight = graph.get_neighbors(current)[next_node]
        path_edges.append({
            'from': current,
            'to': next_node,
            'weight': weight
        })
    
    return jsonify({
        'distance': distances[end],
        'path': path,
        'path_edges': path_edges,
        'all_distances': {k: v for k, v in distances.items() if v != float('infinity')}
    })

@app.route('/api/nodes')
def get_nodes():
    """API endpoint to get available nodes."""
    return jsonify({'nodes': sorted(graph.get_vertices())})

if __name__ == '__main__':
    # Create the sample graph
    create_sample_graph()
    
    # Run the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)
