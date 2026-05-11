from collections import deque

def run_bfs(graph, start_node=0):
    visited = [False] * graph.nodes
    queue = deque([start_node])
    visited[start_node] = True
    result = []

    while queue:
        # Pobieramy wierzchołek z początku kolejki
        v = queue.popleft()
        
        # Dodajemy 1 dla wyświetlania (żeby wierzchołek 0 wyświetlał się jako 1)
        result.append(v + 1) 
        
        # Pobieramy sąsiadów
        for neighbor in graph.get_neighbors(v):
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
                
    return result