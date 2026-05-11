def run_tarjan(graph):
    marks = [0] * graph.nodes
    result_list = []

    def visit(n):
        if marks[n] == 2:
            return
        if marks[n] == 1:
            raise ValueError("error (graph has at least one cycle)")
        
        marks[n] = 1
        
        for m in graph.get_neighbors(n):
            visit(m)
            
        marks[n] = 2
        result_list.append(n + 1)
    for i in range(graph.nodes):
        if marks[i] == 0:
            visit(i)
            
    result_list.reverse()
    
    return result_list