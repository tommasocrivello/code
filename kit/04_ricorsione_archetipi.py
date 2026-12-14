import copy


class RecursionArchetypes:
    def __init__(self, G):
        self.G = G
        self._best_path = []
        self._best_weight = 0.0

    # [HELPER PESO] Somma i pesi degli archi di un cammino (lista di nodi)
    def _calcola_peso(self, percorso):
        return sum(self.G[percorso[i]][percorso[i + 1]]["weight"] for i in range(len(percorso) - 1))

    # ==========================================================================
    # [ARCHETIPO 1] PESO MINIMO (source -> target) CON PRUNING (Sentieri)
    # ==========================================================================
    def cammino_minimo_st(self, source, target):
        self._best_path = []
        self._best_weight = float("inf")  # [INIT MIN] Sempre +infinito
        self._ric_min_st([source], 0.0, target)
        return self._best_path, self._best_weight

    def _ric_min_st(self, parziale, peso_corrente, target):
        if peso_corrente >= self._best_weight:  # [PRUNING] Taglia rami gia peggiori
            return
        if parziale[-1] == target:  # [CASO BASE] Arrivato a destinazione
            self._best_weight = peso_corrente
            self._best_path = list(parziale)  # [COPIA] Mai assegnare parziale diretta!
            return  # [RETURN] Obbligatorio nel caso base

        ultimo = parziale[-1]
        for vicino in self.G.neighbors(ultimo):
            if vicino not in parziale:
                w = self.G[ultimo][vicino]["weight"]
                parziale.append(vicino)
                self._ric_min_st(parziale, peso_corrente + w, target)
                parziale.pop()  # [BACKTRACKING]

    # ==========================================================================
    # [ARCHETIPO 2] PESO MASSIMO, LUNGHEZZA FISSA (LUN nodi) + VINCOLO CUSTOM (Pubblicazioni)
    # ==========================================================================
    def cammino_massimo_lunghezza_fissa(self, source, lunghezza, mappa_set=None):
        self._best_path = []
        self._best_weight = -1  # [INIT MAX] Sempre -1 o -float("inf")
        self._ric_max_fissa([source], 0.0, lunghezza, mappa_set)
        return self._best_path, self._best_weight

    def _ric_max_fissa(self, parziale, peso_corrente, lunghezza, mappa_set):
        if len(parziale) == lunghezza:  # [CASO BASE] Esattamente LUN nodi
            if peso_corrente > self._best_weight:
                self._best_weight = peso_corrente
                self._best_path = copy.deepcopy(parziale)
            return  # [RETURN] Senza questo esplode oltre LUN!

        ultimo = parziale[-1]
        for vicino in self.G.neighbors(ultimo):
            if vicino not in parziale:
                w = self.G[ultimo][vicino]["weight"]
                parziale.append(vicino)
                if mappa_set is None or self._vincolo_set_comune(parziale, mappa_set):
                    self._ric_max_fissa(parziale, peso_corrente + w, lunghezza, mappa_set)
                parziale.pop()  # [BACKTRACKING]

    # [VINCOLO SET] Interseca i set di attributi (es. paesi) di tutti i nodi in parziale
    def _vincolo_set_comune(self, nodi, mappa_set):
        comuni = mappa_set.get(nodi[0].id, set()).copy()
        for n in nodi[1:]:
            comuni.intersection_update(mappa_set.get(n.id, set()))
            if not comuni:
                return False
        return bool(comuni)

    # ==========================================================================
    # [ARCHETIPO 3] PESO MASSIMO (source -> target) CON AL MASSIMO T ARCHI (Pratiche)
    # ==========================================================================
    def cammino_massimo_max_archi(self, source, target, max_archi):
        self._best_path = []
        self._best_weight = -1
        self._ric_max_t([source], 0.0, target, max_archi)
        return self._best_path, self._best_weight

    def _ric_max_t(self, parziale, peso_corrente, target, max_archi):
        if parziale[-1] == target:  # [CASO BASE 1] Destinazione raggiunta
            if peso_corrente > self._best_weight:
                self._best_weight = peso_corrente
                self._best_path = list(parziale)
            return
        if len(parziale) - 1 == max_archi:  # [CASO BASE 2] Raggiunto limite T archi
            return

        ultimo = parziale[-1]
        for vicino in self.G.neighbors(ultimo):
            if vicino not in parziale:
                w = self.G[ultimo][vicino]["weight"]
                parziale.append(vicino)
                self._ric_max_t(parziale, peso_corrente + w, target, max_archi)
                parziale.pop()  # [BACKTRACKING]

    # ==========================================================================
    # [ARCHETIPO 4] PESO MINIMO GLOBALE (weight > S, >= 2 ARCHI) (Lab 12)
    # ==========================================================================
    def cammino_minimo_globale_soglia(self, soglia):
        self._best_path = []
        self._best_weight = float("inf")
        for nodo in self.G.nodes():  # [LOOP SORGENTI] Nessuna partenza fissa
            self._ric_globale([nodo], 0.0, soglia)
        return self._best_path, self._best_weight

    def _ric_globale(self, parziale, peso_corrente, soglia):
        if peso_corrente >= self._best_weight:  # [PRUNING]
            return
        if len(parziale) >= 3:  # [CASO BASE] Almeno 2 archi (pesi > 0 -> stop subito)
            self._best_weight = peso_corrente
            self._best_path = list(parziale)
            return

        ultimo = parziale[-1]
        for vicino in self.G.neighbors(ultimo):
            w = self.G[ultimo][vicino]["weight"]
            if vicino not in parziale and w > soglia:
                parziale.append(vicino)
                self._ric_globale(parziale, peso_corrente + w, soglia)
                parziale.pop()  # [BACKTRACKING]
