# ==============================================================================
# [STRUTTURA TIPICA D'ESAME] MODEL COMPLETAMENTE VUOTO DA IMPLEMENTARE
# ==============================================================================
class Model:
    def __init__(self):
        # [ALERT BUG VISTO IN AULA]
        # Inizializza sempre il dizionario come {} (NON None!), altrimenti
        # self._dizionario_fasi[id] = fase lancia TypeError ('NoneType' object...).
        #
        # [CHECKLIST METODI DA SCRIVERE]
        # 1. crea_grafo(self, x):
        #    - Carica tutte le fasi con DAO.getAllFasi() -> costruisci id_map {id_fase: Fase}.
        #    - Crea grafo ORIENTATO: self._grafo = nx.DiGraph() (primo DiGraph del corso!).
        #    - Aggiungi nodi filtrati con DAO.getNodi(x, self._dizionario_fasi).
        #    - Aggiungi archi pesati da DAO.getArchi() SOLO se entrambi i nodi sono nel grafo!
        #      Chiama l'attributo peso "weight": self._grafo.add_edge(u, v, weight=w).
        #    - Verifica test: x=2 -> 30 nodi, 92 archi | x=5 -> 23 nodi, 63 archi.
        #
        # 2. [ARCHETIPO 3 D'ESAME] cerca_percorso_massimo(self, t):
        #    - Obiettivo: durata MASSIMA da fase_partenza a fase_arrivo con AL MASSIMO t archi.
        #    - Init: self._percorso_massimo = [], self._peso_massimo = -1.
        #    - Caso base 1: if parziale[-1] == self._fase_arrivo -> aggiorna ottimo (deepcopy) + return.
        #    - Caso base 2: if len(parziale) - 1 == t -> return (raggiunto limite massimo di archi!).
        #    - Passo ricorsivo: for vicino in self._grafo.neighbors(parziale[-1]):
        #      se vicino not in parziale -> append, ricorri, pop (backtracking).
        pass