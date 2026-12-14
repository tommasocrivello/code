from collections import deque
import networkx as nx


class TraversalAndPathsNX:
    def __init__(self, G):
        self.G = G

    # [COMPONENTI CONNESSE] Numero totale (solo su grafi non orientati nx.Graph)
    def get_num_connected_components(self):
        return nx.number_connected_components(self.G)

    # [BFS / DFS TREE] Raggiungibili con NetworkX (esclude start se richiesto)
    def get_reachable_nx(self, start, exclude_start=True):
        albero = nx.bfs_tree(self.G, start)  # Oppure nx.dfs_tree(self.G, start)
        nodi = list(albero.nodes())
        if exclude_start and start in nodi:
            nodi.remove(start)
        return nodi

    # [DFS RICORSIVA] Visita in profondita O(V+E) con set + lista ordinata
    def get_reachable_dfs_recursive(self, start, exclude_start=True):
        visitati = set()
        elenco = []

        def ricorri(nodo):
            visitati.add(nodo)
            elenco.append(nodo)
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    ricorri(vicino)

        ricorri(start)
        if exclude_start:
            elenco.remove(start)
        return elenco

    # [BFS ITERATIVA] Visita in ampiezza O(V+E) con deque (nessun RecursionError)
    def get_reachable_bfs_iterative(self, start, exclude_start=True):
        visitati = {start}
        da_visitare = deque([start])
        elenco = [] if exclude_start else [start]

        while da_visitare:
            nodo = da_visitare.popleft()  # [FIFO] Usa pop() per trasformarla in DFS iterativa
            for vicino in self.G.neighbors(nodo):
                if vicino not in visitati:
                    visitati.add(vicino)
                    elenco.append(vicino)
                    da_visitare.append(vicino)
        return elenco

    # [DIJKSTRA] Cammino minimo pesato (pesi >= 0); proteggi SEMPRE con try/except!
    def shortest_path_dijkstra(self, source, target):
        try:
            peso, percorso = nx.single_source_dijkstra(self.G, source, target, weight="weight")
            return peso, percorso
        except nx.NetworkXNoPath:
            return float("inf"), []

    # [SHORTEST SIMPLE PATHS] Cammino minimo globale con archi > S e >= 2 archi (Lab 12)
    def shortest_path_filtered_nx(self, soglia):
        G_filt = nx.Graph()
        for u, v, d in self.G.edges(data=True):
            if d["weight"] > soglia:
                G_filt.add_edge(u, v, weight=d["weight"])

        best_path, best_weight = [], float("inf")
        nodi = list(G_filt.nodes())
        for i in range(len(nodi)):
            for j in range(i + 1, len(nodi)):
                try:
                    for path in nx.shortest_simple_paths(G_filt, nodi[i], nodi[j], weight="weight"):
                        if len(path) >= 3:
                            w = sum(G_filt[path[k]][path[k + 1]]["weight"] for k in range(len(path) - 1))
                            if w < best_weight:
                                best_weight, best_path = w, path
                            break  # [OTTIMO] Il primo valido e gia il piu corto per la coppia
                except nx.NetworkXNoPath:
                    continue
        return best_path, best_weight

    # [FLOYD-WARSHALL] All-Pairs Shortest Path O(V^3) (solo grafi piccoli)
    def all_pairs_distances(self):
        return {a: dict(b) for a, b in nx.floyd_warshall(self.G, weight="weight").items()}
