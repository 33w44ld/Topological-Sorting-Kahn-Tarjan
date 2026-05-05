def to_tikz(graph):
    """Generuje kod TikZ dla aktualnej reprezentacji grafu."""
    print("\\begin{tikzpicture}[node distance=2cm, every node/.style={circle, draw, fill=red!50}]")
    
    # Rysowanie wierzchołków (ułożenie w okręgu dla czytelności)
    import math
    for i in range(graph.nodes):
        angle = 360 / graph.nodes * i
        x = 2 * math.cos(math.radians(angle))
        y = 2 * math.sin(math.radians(angle))
        print(f"  \\node ({i}) at ({x:.2f}, {y:.2f}) {{{i+1}}};")
    
    # Rysowanie krawędzi
    print("  \\path[->, thick]")
    for u in range(graph.nodes):
        neighbors = graph.get_neighbors(u)
        for v in neighbors:
            print(f"    ({u}) edge ({v})")
    
    print("  ;")
    print("\\end{tikzpicture}")
