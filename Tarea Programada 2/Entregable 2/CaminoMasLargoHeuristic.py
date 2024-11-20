import heapq
import time
from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)

    def add_edge(self, u, v, weight):
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))

    def heuristic(self, node, end):
        if node not in self.graph:
            return 0
        
        total_weight = sum(weight for neighbor, weight in self.graph[node])
        num_neighbors = len(self.graph[node])

        return total_weight / num_neighbors if num_neighbors > 0 else 0

    def find_path(self, start, end, time_limit):
        pq = []
        heapq.heappush(pq, (self.heuristic(start, end), 0, start, [start]))
        visited = set()
        longest_length = -1
        best_path = []
        best_duration = 0

        while pq:
            heuristic, current_time, current_node, path = heapq.heappop(pq)

            if (current_node, tuple(path)) in visited:
                continue
            visited.add((current_node, tuple(path)))

            if current_node == end and current_time <= time_limit:
                longest_length = len(path)
                best_path = path
                best_duration = current_time
                break
            
            for neighbor, weight in self.graph[current_node]:
                new_time = current_time + weight
                if new_time <= time_limit and neighbor not in path:
                    heapq.heappush(pq, (self.heuristic(neighbor, end), new_time, neighbor, path + [neighbor]))

        return longest_length, best_duration, best_path

g = Graph()

# edges = [
#     ("O", "U", 2), ("I", "N", 7), ("R", "A", 2), ("D", "I", 8), ("U", "V", 3), 
#     ("R", "L", 7), ("K", "D", 1), ("M", "R", 4), ("S", "I", 6), ("S", "K", 4), 
#     ("L", "G", 2), ("S", "E", 4), ("W", "I", 9), ("L", "X", 1), ("A", "H", 7), 
#     ("L", "P", 4), ("F", "Q", 9), ("K", "N", 3), ("R", "E", 2), ("H", "J", 3), 
#     ("Q", "G", 1), ("B", "Q", 2), ("I", "L", 7), ("F", "P", 1), ("R", "X", 1), 
#     ("L", "R", 9), ("C", "T", 2), ("R", "N", 3), ("F", "C", 7), ("S", "J", 8), 
#     ("H", "X", 8), ("D", "P", 9), ("F", "X", 1), ("G", "K", 2), ("T", "O", 1), 
#     ("X", "U", 5), ("N", "W", 9), ("U", "P", 7), ("W", "Q", 8), ("H", "P", 1), 
#     ("G", "A", 7), ("E", "P", 2), ("I", "S", 8), ("U", "I", 8), ("O", "C", 7), 
#     ("H", "R", 1), ("C", "S", 7), ("S", "B", 1), ("X", "K", 1), ("B", "L", 6)
# ]

edges = [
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

for u, v, weight in edges:
    g.add_edge(u, v, weight)

# start_node = "O"
# end_node = "P"
# time_limit = 100

start_node = "G"
end_node = "D1"
time_limit = 100

start_time = time.time()

longest_path_length, longest_path_duration, longest_path_nodes = g.find_path(start_node, end_node, time_limit)

end_time = time.time()

elapsed_time = end_time - start_time

print(f"Longest path length: {longest_path_length}")
print(f"Longest path duration: {longest_path_duration}")
print(f"Longest path: {longest_path_nodes}")
print(f"Execution time: {elapsed_time:.6f} seconds")
