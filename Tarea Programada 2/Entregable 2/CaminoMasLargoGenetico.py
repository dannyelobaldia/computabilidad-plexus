import random
import time
############
import matplotlib.pyplot as plt
import networkx as nx
import statistics
############
from collections import defaultdict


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

class Population(Graph):
    def __init__(self):
        super().__init__()

    # max_retries deberia conseguir mejores padres
    def random_path(self, start, end, max_retries=10):
        for _ in range(max_retries):
            path = [start]
            current = start
            while current != end:
                next_nodes = [node for node in self.edges[current] if node not in path]
                if not next_nodes:
                    break
                current = random.choice(next_nodes)
                path.append(current)
            if path[-1] == end and len(set(path)) == len(path):
                return path
        return [start]

    # Fitness definido sobre la longitud del path, solo mide que no se pase del limite
    def fitness(self, path, time_limit):
        if not path or len(path) < 2:
            return 0
        if len(path) != len(set(path)):
            return 0
        total_time = 0
        for i in range(len(path) - 1):
            edge = (path[i], path[i + 1])
            if edge not in self.weights:
                return 0
            total_time += self.weights[edge]
        if total_time > time_limit:
            return 0
        return len(path)

    # crea desde 1 hasta n/2-1 nodos mutados
    def mutate(self, path):
        if len(path) < 3:
            return path
        
        num_mutations = random.randint(1, (len(path) // 2) - 1)
        # excluye a los nodos extremos para que los caminos sean validos
        indexes = random.sample(range(1, len(path) - 2), num_mutations)

        new_path = path[:]

        for index in indexes:
            possible_nodes = [node for node in self.edges[path[index-1]] if node not in new_path]
            if possible_nodes:

                new_node = random.choice(possible_nodes)
                if (path[index - 1], new_node) in self.weights:
                    new_path[index] = new_node
        return new_path

    # reparador de caminos (generar mejores crossovers)
    # def repair_path(self, path):
    #     new_path = path
    #     # Intentar ajustar el camino para que sea calido
    #     for i in range(len(new_path) - 2): # evita al ultimo nodo
    #         edge = (new_path[i], new_path[i + 1])
    #         if edge not in self.weights:
    #             # Reconectar nodos que no esten conectados, o reconstruir camino
    #             possible_nodes = [node for node in self.edges[new_path[i]] if node not in new_path]
    #             if possible_nodes:
    #                 new_node = random.choice(possible_nodes)
    #                 new_path[i + 1] = new_node
    #     return new_path

    # cruza dos caminos en dos puntos diferentes y, si no funcionan, los trata de reconstruir
    def crossover(self, path1, path2):
        common_nodes = set(path1) & set(path2) # nodos en comun
        if not common_nodes:
            return path1

        crossover_point1 = random.randint(1, len(path1) - 2)
        crossover_point2 = random.randint(1, len(path2) - 2)

        new_path = path1[:crossover_point1] + path2[crossover_point2:]
        
        # Crear un nuevo camino
        new_path = [node for i, node in enumerate(new_path) if node not in new_path[:i]]  # Eliminar duplicados

        # usa la fitness function para comprobar validez, es mas eficiente que usar otra func
        if self.fitness(new_path, time_limit) != 0:
            return new_path
        # else:
        #     repaired_path = self.repair_path(new_path)
        #     if self.fitness(repaired_path, time_limit) != 0:
        #         return repaired_path

        return path1

    # Jugar con generaciones y poblacion
    def run_graph(self, start, end, time_limit, tries=75, population_size=750):
        population = [self.random_path(start, end) for _ in range(population_size)]
        population = [path for path in population if path is not None] # elimina los caminos vacios

        longest_path = None
        longest_length = 0
        longest_duration = 0
        counter = tries # contador de 100 iteraciones para dar chance a encontrar una nueva mejor solucion

        #for generation in range(generations):
        while counter > 0:
            population = sorted(population, key=lambda path: self.fitness(path, time_limit), reverse=True)
            # toma la mitad de la poblacion con mayor fitness
            new_population = population[:population_size // 2]
            while len(new_population) < population_size:
                # pueden devolver caminos no funcionales, el padre o un camino funcional
                # mutacion funciona mejor que crossover
                if random.random() < 0.5: # probabilidad de crossover
                    parents = random.sample(new_population, 2)
                    child = self.crossover(parents[0], parents[1])
                else:
                    path = random.choice(new_population)
                    child = self.mutate(path)
                if child:
                    new_population.append(child)
            population = new_population

            # comparador para el contador
            temp_l_path = longest_length

            for path in population:
                fitness_value = self.fitness(path, time_limit)
                if fitness_value > longest_length:
                    total_time = sum(self.weights[(path[i], path[i + 1])] for i in range(len(path) - 1))
                    if total_time <= time_limit:
                        longest_path = path
                        longest_length = fitness_value
                        longest_duration = total_time
            
            if longest_length > temp_l_path:
                counter = tries
                # si se encuentra un nuevo mejor, se reinicia el contador
            else:
                counter-=1

        return longest_path, longest_length, longest_duration

# Funcion para mostrar graficamente el camino seleccionado
def plot_graph(g, path=None):
    G = nx.Graph()
    
    # Preparar grafo
    for (u, v, weight) in edges:
        G.add_edge(u, v, weight=weight)
    
    pos = nx.spring_layout(G, seed=42)
    
    # Dibujae
    plt.figure(figsize=(10, 8))
    nx.draw(G, pos, with_labels=True, node_size=500, node_color='lightblue', font_size=10, font_weight='bold')
    
    # Resaltar camino recorrido
    if path:
        edges_in_path = [(path[i], path[i + 1]) for i in range(len(path) - 1)]
        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color='orange')
        nx.draw_networkx_edges(G, pos, edgelist=edges_in_path, edge_color='red', width=2)
    
    plt.title("Graph Visualization")
    plt.show()

g = Population()

graph_size = input("Select graph size (small/medium/large): ").lower()
do_show_plot = input("Do you want to see the graph? [Y/n]: ").lower()

lengths = []
durations = []
times = []

for _ in range(1, 2):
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

    longest_path, longest_length, longest_duration = g.run_graph(start_node, end_node, time_limit)

    end_time = time.time()

    elapsed_time = end_time - start_time

    print(f"Longest path length: {longest_length}")
    print(f"Longest path duration: {longest_duration}")
    # print(f"length {longest_length}, duration {longest_duration}, time {elapsed_time}")
    # print("---------------------------")
    print(f"Longest path: {longest_path}")
    print(f"Execution time: {elapsed_time:.6f} seconds")
    nodes_visited = len(set(longest_path)) / len(nodes) *100
    print(f"Percentage of nodes visited: {nodes_visited:.2f}%")

    if do_show_plot == "y":
        plot_graph(g, longest_path)

    lengths.append(longest_length)
    durations.append(longest_duration)
    times.append(elapsed_time)

average_length = sum(lengths) / len(lengths) if lengths else 0
average_duration = sum(durations) / len(durations) if durations else 0
average_time = sum(times) / len(times) if times else 0

print(f"Mean data: length:{average_length} duration:{average_duration} time:{average_time}")
