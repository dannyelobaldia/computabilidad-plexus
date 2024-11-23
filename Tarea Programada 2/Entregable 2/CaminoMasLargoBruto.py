from collections import defaultdict
import time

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
        self.edges = defaultdict(list)
        self.weights = {}

    def add_edge(self, from_node, to_node, weight):
        self.edges[from_node].append(to_node)
        self.edges[to_node].append(from_node)
        self.weights[(from_node, to_node)] = weight
        self.weights[(to_node, from_node)] = weight

    def brute_force(self, start, end, path=[]):
        path = path + [start]
        if start == end:
            return [path]
        if start not in self.edges:
            return []
        paths = []
        for node in self.edges[start]:
            if node not in path:
                new_paths = self.brute_force(node, end, path)
                for new_path in new_paths:
                    paths.append(new_path)
        return paths

    def run_graph(self, start, end, time_limit):
        all_paths = self.brute_force(start, end)
        longest_path_length = 0
        longest_path_duration = 0
        longest_path_nodes = []

        for path in all_paths:
            current_time = 0
            current_length = len(path) - 1
            for i in range(len(path) - 1):
                edge = (path[i], path[i + 1])
                current_time += self.weights[edge]
            
            if current_time <= time_limit:
                if current_length > longest_path_length:
                    longest_path_length = current_length
                    longest_path_duration = current_time
                    longest_path_nodes = path

        return longest_path_length, longest_path_duration, longest_path_nodes


g = Graph()

graph_size = input("Select graph size (small/medium/large): ").lower()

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

for u, v, weight in edges:
    g.add_edge(u, v, weight)

start_time = time.time()

longest_length, longest_duration, longest_path = g.run_graph(start_node, end_node, time_limit)

end_time = time.time()

elapsed_time = end_time - start_time

print(f"Longest path length: {longest_length}")
print(f"Longest path duration: {longest_duration}")
print(f"Longest path: {longest_path}")
print(f"Execution time: {elapsed_time:.6f} seconds")