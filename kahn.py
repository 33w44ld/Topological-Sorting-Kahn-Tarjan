from collections import deque

def run_kahn(graph):
    in_degree = [0] * graph.nodes

    for u in range(graph.nodes):
        for v in graph.get_neighbors(u):
            in_degree[v] += 1

    queue = deque([i for i in range(graph.nodes) if in_degree[i] == 0])

    result_list = []

    while queue:
        n = queue.popleft()
        result_list.append(n + 1)

        for m in graph.get_neighbors(n):
            in_degree[m] -= 1
            if in_degree[m] == 0:
                queue.append(m)
                
    if len(result_list) != graph.nodes:
        raise ValueError("error (graph has at least one cycle)")
        
    return result_list