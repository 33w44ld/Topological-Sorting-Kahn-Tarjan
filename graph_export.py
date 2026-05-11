def to_tikz(graph):
    # Generuje kod TikZ dla grafu DAG w układzie warstwowym (layered layout).
    # Wymaga LuaLaTeX i bibliotek: graphs, graphdrawing, layered.
    print("\\begin{tikzpicture}[>=stealth]")
    
    # Stylizacja: 
    # nodes = wygląd kółek (czerwony kolor, brak obramowania, rozmiar)
    # level/sibling distance = odstępy pionowe i poziome
    print("  \\graph [")
    print("    layered layout, ")
    print("    nodes={circle, fill=red!40, minimum size=7mm}, ")
    print("    level distance=1.5cm, ")
    print("    sibling distance=1.5cm")
    print("  ] {")
    
    # Generowanie połączeń między wierzchołkami
    for u in range(graph.nodes):
        neighbors = graph.get_neighbors(u)

        if not neighbors:
            print(f"    {u + 1};")
        else:
            for v in neighbors:
                print(f"    {u + 1} -> {v + 1};")
                
    print("  };")
    print("\\end{tikzpicture}")
    