import time
from collections import defaultdict
import matplotlib.pyplot as plt
import networkx as nx

small_graph = [
    ("P", "L", 6), ("N", "T", 3), ("I", "P", 7), ("E", "I", 8), ("A", "P", 3),
    ("B", "K", 5), ("Q", "K", 6), ("S", "F", 2), ("P", "E", 8), ("M", "K", 9),
    ("H", "Q", 8), ("L", "C", 7), ("D", "T", 6), ("G", "L", 2), ("D", "F", 7),
    ("G", "R", 1), ("Q", "F", 4), ("J", "C", 6), ("H", "P", 5), ("A", "I", 5),
    ("E", "R", 7), ("E", "B", 5), ("M", "N", 8), ("T", "C", 8), ("S", "R", 9)
]

medium_graph = [
    ("O", "U", 2), ("I", "N", 7), ("R", "A", 2), ("D", "I", 8), ("U", "V", 3), 
    ("R", "L", 7), ("K", "D", 1), ("M", "R", 4), ("S", "I", 6), ("S", "K", 4), 
    ("L", "G", 2), ("S", "E", 4), ("W", "I", 9), ("L", "X", 1), ("A", "H", 7), 
    ("L", "P", 4), ("F", "Q", 9), ("K", "N", 3), ("R", "E", 2), ("H", "J", 3), 
    ("Q", "G", 1), ("B", "Q", 2), ("I", "L", 7), ("F", "P", 1), ("R", "X", 1), 
    ("L", "R", 9), ("C", "T", 2), ("R", "N", 3), ("F", "C", 7), ("S", "J", 8), 
    ("H", "X", 8), ("D", "P", 9), ("F", "X", 1), ("G", "K", 2), ("T", "O", 1), 
    ("X", "U", 5), ("N", "W", 9), ("U", "P", 7), ("W", "Q", 8), ("H", "P", 1), 
    ("G", "A", 7), ("E", "P", 2), ("I", "S", 8), ("U", "I", 8), ("O", "C", 7), 
    ("H", "R", 1), ("C", "S", 7), ("S", "B", 1), ("X", "K", 1), ("B", "L", 6)
]

large_graph = [
    ("B", "W", 1), ("Y", "D", 8), ("D", "Z", 7), ("E", "L", 3), ("U", "B", 4),
    ("Q", "L1", 1), ("Z", "C1", 9), ("F", "Q", 2), ("P", "F1", 9), ("S", "J1", 2),
    ("F", "B1", 6), ("A", "Y", 9), ("H", "E1", 7), ("Z", "A1", 1), ("I", "K", 3),
    ("R", "M", 8), ("Z", "N", 8), ("D", "Y", 3), ("P", "E", 6), ("I1", "O", 3),
    ("U", "R", 5), ("J1", "N1", 4), ("E", "B", 3), ("H1", "J", 8), ("B1", "J", 4),
    ("J", "N", 2), ("N1", "A1", 3), ("G", "N1", 7), ("B", "A1", 2), ("I1", "B", 6),
    ("V", "F", 9), ("T", "R", 2), ("K1", "I", 4), ("K", "O", 8), ("W", "X", 9),
    ("N1", "L1", 9), ("L", "M1", 5), ("I", "O", 4), ("G", "A", 3), ("N", "R", 1),
    ("G", "K", 3), ("A1", "P", 5), ("R", "E", 3), ("L1", "Y", 1), ("Q", "A", 6),
    ("C", "U", 5), ("B", "O", 7), ("B", "E", 6), ("H", "H1", 5), ("X", "F", 3),
    ("Q", "Y", 5), ("Z", "J1", 2), ("M", "A1", 9), ("T", "S", 8), ("D1", "Y", 4),
    ("W", "C1", 3), ("K1", "D", 3), ("F", "J", 4), ("B1", "O", 1), ("E", "L1", 8),
    ("H", "K1", 9), ("O", "R", 6), ("B1", "I", 5), ("K1", "C", 6), ("I1", "A1", 8),
    ("F1", "D1", 7), ("O", "B", 3), ("N", "X", 2), ("A", "N1", 9), ("L1", "M1", 1),
    ("G", "H", 1), ("P", "C1", 5), ("P", "V", 1), ("I1", "H", 2), ("M1", "L1", 1),
    ("A1", "T", 1), ("C1", "J1", 2), ("F1", "J", 1), ("Y", "E", 5), ("K", "B1", 9)
]

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v, weight):
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))

    def run_graph(self, start, end, time_limit, max_solutions = 5):
        def backtrack(node, current_time, path, visited):
            nonlocal solution_count

            if current_time > time_limit:
                return

            if node == end:
                solution = (len(path), current_time, path[:])
                solutions.append(solution)
                solution_count += 1
                if solution_count >= max_solutions:
                    raise StopIteration
                return

            for neighbor, weight in sorted(self.graph[node], key=lambda x: x[1]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    path.append(neighbor)
                    try:
                        backtrack(neighbor, current_time + weight, path, visited)
                    except StopIteration:
                        raise
                    path.pop()
                    visited.remove(neighbor)

        solutions = []
        solution_count = 0

        visited = set()
        visited.add(start)

        try:
            backtrack(start, 0, [start], visited)
        except StopIteration:
            pass

        if solutions:
            return max(solutions, key=lambda x: (x[0], x[1]))
        else:
            return None

def plot_graph(g, path=None):
    G = nx.Graph()
    
    # Preparar grafo
    for (u, v, weight) in edges:
        G.add_edge(u, v, weight=weight)
    
    pos = nx.spring_layout(G, seed=42)
    
    # Dibujar
    plt.figure(figsize=(10, 8))
    nx.draw(G, pos, with_labels=True, node_size=500, node_color='lightblue', font_size=10, font_weight='bold')
    
    # Resaltar camino recorrido
    if path:
        edges_in_path = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='orange')
        nx.draw_networkx_edges(G, pos, edgelist=edges_in_path, edge_color='red', width=2)
    
    plt.title("Graph Visualization")
    plt.show()

g = Graph()

graph_size = input("Select graph size (small/medium/large): ").lower()
do_show_plot = input("Do you want to see the graph? [Y/n]: ").lower()

if graph_size == "small":
    edges = small_graph
    start_node = "A"
    end_node = "K"
    time_limit = 100
elif graph_size == "medium":
    edges = medium_graph
    start_node = "O"
    end_node = "P"
    time_limit = 100
elif graph_size == "large":
    edges = large_graph
    start_node = "G"
    end_node = "D1"
    time_limit = 100
else:
    print("Invalid selection! Defaulting to small graph.")
    edges = small_graph
    start_node = "A"
    end_node = "K"
    time_limit = 100

nodes = set()
for u, v, weight in edges:
    g.add_edge(u, v, weight)
    nodes.add(u)
    nodes.add(v)

start_time = time.time()

longest_length, longest_duration, longest_path = g.run_graph(start_node, end_node, time_limit)

end_time = time.time()

elapsed_time = end_time - start_time

nodes_visited = (len(set(longest_path)) / len(nodes)) * 100

print(f"Longest path length: {longest_length}")
print(f"Longest path duration: {longest_duration}")
print(f"Longest path: {longest_path}")
print(f"Execution time: {elapsed_time:.6f} seconds")
print(f"Percentage of nodes visited: {nodes_visited:.2f}%")

if do_show_plot == "y":
    plot_graph(g, longest_path)
