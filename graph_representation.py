class Graph:
    """Klasa bazowa dla wszystkich reprezentacji."""
    def __init__(self, nodes_count):
        self.nodes = nodes_count

    def find_edge(self, u, v):
        raise NotImplementedError

    def print_me(self):
        raise NotImplementedError
    
    def get_neighbors(self, u):
        """Kluczowa metoda dla kolegi (BFS/DFS/Kahn/Tarjan)."""
        raise NotImplementedError

class MatrixGraph(Graph):
    def __init__(self, nodes_count, data):
        super().__init__(nodes_count)
        # Zakładamy, że data to macierz nxn z 0 i 1
        self.matrix = data

    def find_edge(self, u, v):
        if 0 <= u < self.nodes and 0 <= v < self.nodes:
            return self.matrix[u][v] == 1
        return False

    def print_me(self):
        print("   " + " ".join(f"{i:2}" for i in range(self.nodes)))
        print("  " + "---" * self.nodes)
        for i, row in enumerate(self.matrix):
            print(f"{i:1} | " + "  ".join(map(str, row)))

    def get_neighbors(self, u):
        return [v for v, edge in enumerate(self.matrix[u]) if edge == 1]

class ListGraph(Graph):
    def __init__(self, nodes_count, data):
        super().__init__(nodes_count)
        # Zakładamy, że data to słownik {u: [v1, v2...]}
        self.adj_list = data

    def find_edge(self, u, v):
        return v in self.adj_list.get(u, [])

    def print_me(self):
        for u, neighbors in self.adj_list.items():
            print(f"{u}: " + ", ".join(map(str, neighbors)))

    def get_neighbors(self, u):
        return self.adj_list.get(u, [])

class TableGraph(Graph):
    def __init__(self, nodes_count, data):
        super().__init__(nodes_count)
        # Konwersja na listę krawędzi (u, v)
        self.edges = []
        if isinstance(data, list): # Jeśli dostajemy macierz
            for i in range(nodes_count):
                for j in range(nodes_count):
                    if data[i][j] == 1:
                        self.edges.append((i, j))
        elif isinstance(data, dict): # Jeśli dostajemy listę następników
            for u, neighbors in data.items():
                for v in neighbors:
                    self.edges.append((u, v))

    def find_edge(self, u, v):
        return (u, v) in self.edges

    def print_me(self):
        print("Edge Table:")
        for u, v in self.edges:
            print(f"({u} -> {v})")

    def get_neighbors(self, u):
        return [v for start, v in self.edges if start == u]

def create_graph(raw_data, rep_type):
    """Fabryka tworząca odpowiedni obiekt grafu z automatyczną konwersją."""
    nodes = len(raw_data)
    
    if rep_type == "matrix":
        return MatrixGraph(nodes, raw_data)
    
    elif rep_type == "list":
        # Konwersja macierzy na słownik (listę sąsiedztwa)
        adj_dict = {}
        for i in range(nodes):
            adj_dict[i] = [j for j, val in enumerate(raw_data[i]) if val == 1]
        return ListGraph(nodes, adj_dict)
    
    elif rep_type == "table":
        return TableGraph(nodes, raw_data)
    
    else:
        raise ValueError(f"Nieznana reprezentacja: {rep_type}")