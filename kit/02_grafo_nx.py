import networkx as nx


class GraphPatterns:
    def __init__(self):
        self.G = nx.Graph()  # [GRAFO] nx.Graph() non orientato | nx.DiGraph() orientato
        self._nodi = []
        self._id_map = {}  # [ID MAP] Inizializza sempre {} e MAI None

    # [BUILD GRAFO] Solo nodi collegati da almeno un arco (aggiunti via add_edge)
    def build_weighted_graph(self, nodi, archi):
        self.G.clear()  # [CLEAR] Obbligatorio se l'utente ricrea il grafo con nuovi filtri
        self._nodi = nodi
        self._id_map = {n.id: n for n in self._nodi}

        fattori = {"autostrada": 1.0, "statale": 1.5, "sterrata": 2.0}
        for r in archi:
            u = self._id_map[r.id_nodo1]
            v = self._id_map[r.id_nodo2]
            peso = float(r.distanza) * fattori[r.tipo]  # [DECIMAL] Sempre float()
            self.G.add_edge(u, v, weight=peso)  # [WEIGHT] Chiama sempre l'attributo "weight"

    # [BUILD FILTRATO] Aggiungi solo nodi gia filtrati e archi interni a quei nodi
    def build_directed_filtered(self, nodi_filtrati, archi_tuple):
        self.G = nx.DiGraph()
        self.G.add_nodes_from(nodi_filtrati)
        for id1, id2, peso in archi_tuple:
            u = self._id_map.get(id1)
            v = self._id_map.get(id2)
            if u in self.G and v in self.G:  # [CHECK NODI] Evita di reinserire nodi esclusi
                self.G.add_edge(u, v, weight=float(peso))

    # [ARCHI PARALLELI] Collassa piu archi tra (u, v) tenendo il peso minimo (o somma con +=)
    def add_edge_keep_min(self, u, v, peso_calcolato):
        if self.G.has_edge(u, v):
            if peso_calcolato < self.G[u][v]["weight"]:
                self.G[u][v]["weight"] = peso_calcolato
        else:
            self.G.add_edge(u, v, weight=peso_calcolato)

    # [MIN/MAX PESI] Gestisce anche il caso grafo vuoto restituendo (None, None)
    def get_edges_weight_min_max(self):
        if self.G.number_of_edges() == 0:
            return None, None
        pesi = [d["weight"] for _, _, d in self.G.edges(data=True)]
        return min(pesi), max(pesi)

    # [SOGLIA] Conta archi strettamente < S e > S (esclude peso == S)
    def count_edges_by_threshold(self, soglia):
        minori = sum(1 for _, _, d in self.G.edges(data=True) if d["weight"] < soglia)
        maggiori = sum(1 for _, _, d in self.G.edges(data=True) if d["weight"] > soglia)
        return minori, maggiori

    # [TOP K ARCHI] Ordina gli archi per peso decrescente
    def get_top_edges(self, k=20):
        archi = list(self.G.edges(data=True))
        archi.sort(key=lambda e: e[2]["weight"], reverse=True)
        return archi[:k]

    # [VICINI E GRADO] Su DiGraph neighbors(u) da i successori uscenti
    def get_neighbors_and_degree(self, nodo):
        vicini = list(self.G.neighbors(nodo))
        return vicini, len(vicini)
