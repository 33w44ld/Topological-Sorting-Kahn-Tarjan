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
        if mode == "--generate":
            # Zadanie 1: Generowanie grafu na podstawie parametrów
            nodes = int(input("nodes> "))
            saturation = float(input("saturation> "))
            
            # Zadanie 2: Odporność na błędy - walidacja zakresów
            if nodes <= 0:
                print("Błąd: Liczba wierzchołków musi być większa od 0.")
                sys.exit(1)
            if not (0 <= saturation <= 1):
                print("Błąd: Nasycenie musi być w przedziale [0, 1].")
                sys.exit(1)
                
            raw_data = gen.generate_dag(nodes, saturation)

        elif mode == "--user-provided":
            # Zadanie 1: Wczytywanie danych (obsługa heredoc)
            try:
                nodes_input = input("nodes> ")
                if not nodes_input.strip():
                    raise ValueError("Brak danych wejściowych.")
                nodes = int(nodes_input)
                raw_data = gen.load_from_user(nodes)
            except EOFError:
                print("\nBłąd: Przedwczesny koniec strumienia danych (Heredoc Error).")
                sys.exit(1)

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
                # Zadanie 3: Wyszukiwanie krawędzi
                u = int(input("from> "))
                v = int(input("to> "))
                if graph.find_edge(u, v):
                    print(f"True: edge ({u},{v}) exists in the Graph.")
                else:
                    print(f"False: edge ({u},{v}) does not exist in the Graph.")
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
                print("  bfs    - uruchamia przeszukiwanie wszerz (część kolegi)")
                print("  dfs    - uruchamia przeszukiwanie w głąb (część kolegi)")
                print("  kahn   - sortowanie topologiczne algorytmem Kahna (część kolegi)")
                print("  tarjan - sortowanie topologiczne algorytmem Tarjana (część kolegi)")
                print("  exit   - kończy działanie programu\n")
            else:
                print("Błąd: Nieznana akcja.")
                
        except ValueError:
            print("Błąd: Podaj poprawne numery wierzchołków.")
        except KeyboardInterrupt:
            break

if __name__ == "__main__":
    main()