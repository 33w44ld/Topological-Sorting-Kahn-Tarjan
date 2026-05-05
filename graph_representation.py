class Graph:
    """Klasa bazowa dla wszystkich reprezentacji."""
    def __init__(self, nodes_count):
        self.nodes = nodes_count

    def find_edge(self, u, v):
        raise NotImplementedError

    def print_me(self):
        raise NotImplementedError
    
    def get_neighbors(self, u):
        raise NotImplementedError

class MatrixGraph(Graph):
    def __init__(self, nodes_count, data):
        super().__init__(nodes_count)
        self.matrix = data

    def find_edge(self, u, v):
        if 0 <= u < self.nodes and 0 <= v < self.nodes:
            return self.matrix[u][v] == 1
        return False

    def print_me(self):
        # Nagłówek kolumn od 1
        header_indices = [f"{i+1}" for i in range(self.nodes)]
        header = "     " + " ".join(header_indices)
        print(header)
        print("    " + "-" * (len(header) - 4))
        
        for i, row in enumerate(self.matrix):
            if isinstance(row, list):
                row_str = " ".join(map(str, row))
            else:
                row_str = str(row)
            # Numer wiersza od 1
            print(f"{i+1:2} |  {row_str}")

    def get_neighbors(self, u):
        return [v for v, edge in enumerate(self.matrix[u]) if edge == 1]

class ListGraph(Graph):
    def __init__(self, nodes_count, data):
        super().__init__(nodes_count)
        self.adj_list = data

    def find_edge(self, u, v):
        return v in self.adj_list.get(u, [])

    # POPRAWIONE WCIĘCIE: teraz print_me należy do klasy
    def print_me(self):
        for u, neighbors in self.adj_list.items():
            # Tłumaczenie indeksów na 1, 2, 3...
            neighbors_str = ", ".join(map(str, [n + 1 for n in neighbors]))
            print(f"{u + 1}: {neighbors_str}")

    def get_neighbors(self, u):
        return self.adj_list.get(u, [])

class TableGraph(Graph):
    def __init__(self, nodes_count, data):
        super().__init__(nodes_count)
        self.edges = []
        if isinstance(data, list): 
            for i in range(nodes_count):
                for j in range(nodes_count):
                    if data[i][j] == 1:
                        self.edges.append((i, j))
        elif isinstance(data, dict): 
            for u, neighbors in data.items():
                for v in neighbors:
                    self.edges.append((u, v))

    def find_edge(self, u, v):
        return (u, v) in self.edges

    def print_me(self):
        print("-----------------------")
        # Sortujemy dla ładnego wyglądu
        sorted_edges = sorted(self.edges)
        for i, (u, v) in enumerate(sorted_edges):
            # Tłumaczenie na 1-based indexing dla spójności
            print(f"{i+1:2}. [ {u+1} -> {v+1} ]")
        print("-----------------------\n")

    def get_neighbors(self, u):
        return [v for start, v in self.edges if start == u]

def create_graph(raw_data, rep_type):
    """Fabryka tworząca odpowiedni obiekt grafu."""
    nodes = len(raw_data)
    
    if rep_type == "matrix":
        return MatrixGraph(nodes, raw_data)
    
    elif rep_type == "list":
        adj_dict = {}
        for i in range(nodes):
            adj_dict[i] = [j for j, val in enumerate(raw_data[i]) if val == 1]
        return ListGraph(nodes, adj_dict)
    
    elif rep_type == "table":
        return TableGraph(nodes, raw_data)
    
    else:
        raise ValueError(f"Nieznana reprezentacja: {rep_type}")