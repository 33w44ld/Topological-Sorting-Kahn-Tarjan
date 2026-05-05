import sys
import graph_generation as gen
import graph_representation as rep

def main():
    # --- Zadanie 1: Obsługa argumentów wejściowych ---
    if len(sys.argv) < 2:
        print("Błąd: Brak argumentu trybu (--generate lub --user-provided).")
        sys.exit(1)

    mode = sys.argv[1]
    raw_data = None

    try:
        if "--generate" in sys.argv:
            nodes = int(input("nodes> "))
            sat_input = float(input("saturation> "))  
            if not (0 <= sat_input <= 100):
                print("Błąd: Nasycenie musi być w przedziale od 0 do 100.")
                sys.exit(1) 
            sat = sat_input / 100.0 
            raw_data = gen.generate_dag(nodes, sat)
            

        elif "--user-provided" in sys.argv:
            nodes = int(input("nodes> "))
            raw_data = []
            for i in range(nodes):
                # Wyświetlamy i+1 (np. 1>), ale wczytujemy liczby
                line = input(f"{i+1}> ").split()
                # Zamieniamy wpisane liczby na inty i odejmujemy 1, 
                # żeby wewnątrz programu wierzchołek '1' był indeksem '0'
                neighbors = [int(x) - 1 for x in line]
                
                # Tworzymy wiersz macierzy (same zera)
                row = [0] * nodes
                for v in neighbors:
                    if 0 <= v < nodes:
                        row[v] = 1
                raw_data.append(row)

        else:
            print(f"Błąd: Nieznany tryb '{mode}'.")
            sys.exit(1)

    except ValueError:
        print("Błąd: Nieprawidłowy format danych (oczekiwano liczby).")
        sys.exit(1)

    # --- Zadanie 2: Wybór reprezentacji ---
    rep_type = input("representation> ").strip().lower()
    
    try:
        graph = rep.create_graph(raw_data, rep_type)
    except ValueError as e:
        print(f"Błąd: {e}")
        sys.exit(1)

    # --- Zadanie 2: Interfejs akcji ---
    while True:
        try:
            cmd = input("action> ").strip().lower()
            
            if cmd == "exit":
                break
            elif cmd == "print":
                graph.print_me() # Zadanie 2: Wypisanie reprezentacji
            elif cmd == "find":
                u = int(input("from> ")) - 1 # odejmujemy 1
                v = int(input("to> ")) - 1   # odejmujemy 1
                print(graph.find_edge(u, v))
                if graph.find_edge(u, v):
                    print(f"True: edge ({u+1},{v+1}) exists in the Graph.")
                else:
                    print(f"False: edge ({u+1},{v+1}) does not exist in the Graph.")
            elif cmd == "export":
                # Zadanie dodatkowe: TikZ
                import graph_export
                graph_export.to_tikz(graph)
            elif cmd in ["bfs", "dfs", "kahn", "tarjan"]:
                # Miejsce na implementację kolegi (Zadanie 4 i 5)
                import algorithms
                algorithms.run(graph, cmd)
            elif cmd == "help":
                print("\nDostępne komendy:")
                print("  print  - wypisuje graf w aktualnej reprezentacji")
                print("  find   - sprawdza czy istnieje krawędź między wierzchołkami")
                print("  export - generuje kod TikZ do LaTeXa")
                print("  bfs    - uruchamia przeszukiwanie wszerz")
                print("  dfs    - uruchamia przeszukiwanie w głąb")
                print("  kahn   - sortowanie topologiczne algorytmem Kahna")
                print("  tarjan - sortowanie topologiczne algorytmem Tarjana")
                print("  exit   - kończy działanie programu\n")
            else:
                print("Błąd: Nieznana akcja.")
                
        except ValueError:
            print("Błąd: Podaj poprawne numery wierzchołków.")
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()