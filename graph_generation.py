import random

def generate_dag(nodes, saturation):
    """
    Tworzy DAG wypełniając górny trójkąt macierzy sąsiedztwa.
    Zapewnia to acykliczność, bo krawędź idzie tylko od mniejszego do większego indeksu.
    """
    matrix = [[0 for _ in range(nodes)] for _ in range(nodes)]
    
    # Maksymalna liczba krawędzi w górnym trójkącie to (n*(n-1))/2
    possible_edges = []
    for i in range(nodes):
        for j in range(i + 1, nodes):
            possible_edges.append((i, j))
            
    # Losujemy krawędzie zgodnie z nasyceniem
    num_to_add = int(len(possible_edges) * saturation)
    edges_to_add = random.sample(possible_edges, num_to_add)
    
    for u, v in edges_to_add:
        matrix[u][v] = 1
        
    return matrix
