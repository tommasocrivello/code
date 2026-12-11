import copy

from networkx.algorithms.traversal import dfs_tree

from Pubblicazioni.database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._lista_autori = []
        self._dizionario_autori = {}
        self._grafo = None

        self._percorso_massimo = []
        self._peso_massimo = -1

        # Aggiunta per gestire le verifiche richieste nella ricerca del cammino massimo
        self._paesi_autore = None


    # ==========================================================================
    # [STRATEGIA 1: SQL COMPLESSA (JOIN + GROUP BY + COUNT)]
    # Sposta la complessità sul DB: qui in Python basta un ciclo add_edge().
    # ==========================================================================
    def createGraph(self):
        if len(self._lista_autori) != 0:
            pass
        else: # Autori non ancora letti
            self._lista_autori = DAO.read_all_authors() # Li leggo dal database
            for a in self._lista_autori: # Dalla lista costruisco anche il dizionario
                self._dizionario_autori[a.author_id] = a

        # Posso restituire il grafo, se già costruito
        if self._grafo is not None:
            return self._grafo
        # Oppure costruirlo se non già fatto
        self._grafo = nx.Graph()

        # Aggiungo i nodi
        self._grafo.add_nodes_from(self._lista_autori)

        # Aggiungo gli archi, leggendoli direttamente dal database (collaborazioni)
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            # [NOTA PROF] Qui il peso si chiama 'p', ma all'esame chiamalo 'weight'
            self._grafo.add_edge(c.a1, c.a2, p = c.p) # Il peso è già stato estratto dalla query

        return self._grafo


    # Resituisce 20 collaborazioni in ordine di peso decrescente
    def getTopCollaborations(self):
        # Recupero le collaborazioni, avrei potuto usare anche gli archi del grafo per evitare di ripetere la query
        collabs = DAO.read_all_collaborations(self._dizionario_autori)

        # Le ordino
        sorted_collabs = sorted(collabs, key = lambda c: c.p, reverse = True)

        # Poi prendo le top 20
        top_collabs = []
        for i in range(0, 20):
            top_collabs.append(sorted_collabs[i])

        return top_collabs


    # ==========================================================================
    # [STRATEGIA 2: SQL BANALE + LOGICA IN PYTHON]
    # [CONSIGLIO PROF] Se all'esame ti blocchi con GROUP BY / COUNT / self-JOIN,
    # tira fuori le righe grezze con una SELECT semplice e fai il conteggio qui!
    # ==========================================================================
    def createGraphWithSimpleSQL(self):
        if len(self._lista_autori) != 0:
            pass
        else:
            self._lista_autori = DAO.read_all_authors()
            for a in self._lista_autori:
                self._dizionario_autori[a.author_id] = a

        if self._grafo is not None:
            return self._grafo
        self._grafo = nx.Graph()

        self._grafo.add_nodes_from(self._lista_autori)

        # Aggiungo gli archi, leggendo le authorship e poi costruendo le collaborazioni in Python
        authorships = DAO.read_all_authorships()

        # Creo il dizionario authors_by_publication, dove ogni chiave è l'id pubblicazione,
        # e per ogni pubblicazione memorizzo una lista di oggetti di tipo autore
        authors_by_publication = {}
        for row in authorships:
            publication_id = row['publication_id']
            author_id = row['author_id']
            if publication_id not in authors_by_publication: # Se la lista di autori per quella pubblicazione non c'è ancora
                authors_by_publication[publication_id] = [] # La creo, vuota
            # Poi aggiungo l'autore a quella pubblicazione (per ogni autore)
            authors_by_publication[publication_id].append(self._dizionario_autori[author_id]) # Popolo

        # Ora costruisco le collaborazioni
        for coauthors in authors_by_publication.values(): # Per lista di autori associata a ciascuna pubblicazione
            for i in range(0, len(coauthors)): # Provo a combinare ogni autore in quella lista ...
                for j in range(i+1, len(coauthors)): # ... con ogni autore in quella lista (evitando di combinare lo stesso autore e facendolo in un solo verso)
                    a1 = coauthors[i]
                    a2 = coauthors[j]
                    if self._grafo.has_edge(a1, a2): # Se c'era già un arco (collaborazione) tra quei due autori, incremento il peso
                        self._grafo[a1][a2]['p'] += 1
                    else:
                        self._grafo.add_edge(a1, a2,p = 1) # Altrimenti la creo con peso 1

        return self._grafo


    # Approccio per calcolare la componente connessa usando l'implementazione
    # della visita in profondità fornita da NetworkX, dfs_tree()
    def calcolaComponenteConnessa(self, nodo_sorgente):

        albero = nx.dfs_tree(self._grafo, nodo_sorgente)
        return albero


    # Approccio basato su una implementazione della visita in profondità
    # seguendo lo pseudocodice mostrato, con soluzione ricorsiva
    def visita_in_profondita_ricorsiva(self, nodo_sorgente):

        visitati = set() # Insieme che uso per tener traccia dei nodi già visitati
        elenco_nodi = [] # Lista che terrà in ordine i nodi dell'albero di visita

        # Funzione ricorsiva
        def ricorsione(nodo):

            visitati.add(nodo)
            elenco_nodi.append(nodo)
            for vicino in self._grafo.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        # Faccio partire la ricorsione sul nodo sorgente
        ricorsione(nodo_sorgente)

        return elenco_nodi


    # ==========================================================================
    # >>> [ARCHETIPO 2 D'ESAME] CAMMINO DI PESO MASSIMO A LUNGHEZZA FISSA <<<
    # - Obiettivo: MASSIMO -> inizializza _peso_massimo = -1 (o -float("inf")).
    # - Destinazione: QUALSIASI nodo (conta solo len(parziale) == lunghezza).
    # - Non si può usare NetworkX (Dijkstra trova solo minimi e senza vincoli custom).
    # ==========================================================================
    def calcola_percorso_massimo(self, lunghezza):
        print(lunghezza)
        print(self._nodo_sorgente)
        parziale = [self._nodo_sorgente]

        self._percorso_massimo = []
        self._peso_massimo = -1

        # Caricamento lazy del dizionario {author_id: set_di_paesi} per il vincolo extra
        if self._paesi_autore is None:
            self._paesi_autore = DAO.read_all_author_countries()

        self.ricorsione(lunghezza, parziale)
        print(self._peso_massimo)
        print(self._percorso_massimo)
        return self._percorso_massimo, self._peso_massimo

    def ricorsione(self, lunghezza, parziale):
        # 1. CASO BASE: ho raggiunto ESATTAMENTE il numero di nodi richiesto (LUN)
        if len(parziale) == lunghezza:
            peso = self.calcola_peso_percorso(parziale)

            if peso > self._peso_massimo:
                self._peso_massimo = peso
                self._percorso_massimo = copy.deepcopy(parziale)  # [ALERT] Sempre copia!
            # >>> [ALERT BUG VISTO IN AULA] <<<
            # Senza questo 'return', la ricorsione NON si ferma a lunghezza == LUN
            # e continua a scendere all'infinito!
            return

        # 2. PASSO RICORSIVO + VINCOLO CUSTOM (PRUNING) + BACKTRACKING
        for vicino in self._grafo.neighbors(parziale[-1]):
            if vicino not in parziale:
                parziale.append(vicino)

                # [FILTRO / PRUNING] Scendo nella ricorsione SOLO se tutti gli autori
                # in 'parziale' condividono almeno un paese: taglia enormemente l'albero!
                if self.hannoPaeseComune(parziale):
                    self.ricorsione(lunghezza, parziale)

                parziale.pop()  # [BACKTRACKING] Smonto la mossa per provare il prossimo vicino


    # ==========================================================================
    # [VERIFICA VINCOLO EXTRA] INTERSEZIONE DI INSIEMI (SET)
    # Ogni autore può avere più paesi (set). Interseco progressivamente i set di
    # tutti gli autori in 'parziale': appena l'intersezione diventa vuota -> False.
    # ==========================================================================
    def hannoPaeseComune(self, autori):
        paesi_comuni = self._paesi_autore.get(
            autori[0].author_id, set()
        ).copy()

        for autore in autori[1:]:
            paesi_comuni.intersection_update(
                self._paesi_autore.get(autore.author_id, set())
            )

            if not paesi_comuni:
                return False

        return bool(paesi_comuni)


    # [HELPER STANDARD ESAME] Calcola il peso totale di una lista di nodi
    def calcola_peso_percorso(self, percorso):
        peso_totale = 0
        for i in range(len(percorso)-1):
            u = percorso[i]
            v = percorso[i+1]
            peso_totale += self._grafo[u][v]['p']
        return peso_totale