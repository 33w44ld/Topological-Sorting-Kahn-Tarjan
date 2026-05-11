def run_dfs(graph, start_node=0, visited=None, result=None):
    # Inicjalizacja przy pierwszym wywołaniu
    if visited is None:
        visited = [False] * graph.nodes
    if result is None:
        result = []

    # Oznaczamy węzeł jako odwiedzony
    visited[start_node] = True
    
    # Dodajemy 1 dla spójnego wyświetlania (żeby wierzchołek 0 wyświetlał się jako 1)
    result.append(start_node + 1)

    # Przechodzimy po sąsiadach używając gotowej funkcji z reprezentacji grafu
    for neighbor in graph.get_neighbors(start_node):
        if not visited[neighbor]:
            run_dfs(graph, neighbor, visited, result)

    return result