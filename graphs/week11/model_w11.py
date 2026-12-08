from string import punctuation

from networkx.algorithms.traversal import dfs_tree

from database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        # 🚨 1. PATTERN LISTA + DIZIONARIO (id_map) + GRAFO
        self._lista_autori = []
        self._dizionario_autori = {}
        self._grafo = None


    # 🚨 2. COSTRUZIONE GRAFO (APPROCCIO A: CON QUERY SQL COMPLESSA + ORM)
    # Costruzione del grafo con la query SQL più complessa per gli archi
    # che usa JOIN, GROUP BY e COUNT(*), e poi semplicemente add_edge()
    # sugli oggetti di tipo Collaboration ottenuti dal database
    def createGraph(self):
        # Caching nodi + costruzione id_map
        if len(self._lista_autori) != 0:
            pass
        else: # Autori non ancora letti
            self._lista_autori = DAO.read_all_authors() # Li leggo dal database
            for a in self._lista_autori: # Dalla lista costruisco anche il dizionario
                self._dizionario_autori[a.author_id] = a

        # NOTA: se il grafo dipende da un filtro utente (es. anno/soglia), usa self._grafo.clear() invece di return!
        # Posso restituire il grafo, se già costruito
        if self._grafo is not None:
            return self._grafo
        # Oppure costruirlo se non già fatto
        # ⚠️ DA CAMBIARE ALL'ESAME: nx.Graph(), nx.DiGraph() o nx.MultiGraph()
        self._grafo = nx.Graph()

        # Aggiungo i nodi (NOTA: togli questa riga se la traccia NON vuole i nodi isolati!)
        self._grafo.add_nodes_from(self._lista_autori)

        # Aggiungo gli archi, leggendoli direttamente dal database (collaborazioni)
        collaborations = DAO.read_all_collaborations(self._dizionario_autori)
        for c in collaborations:
            # ⚠️ DA CAMBIARE ALL'ESAME: nome attributo peso (p / weight)
            self._grafo.add_edge(c.a1, c.a2, p = c.p) # Il peso è già stato estratto dalla query

        return self._grafo


    # 🚨 3. ORDINAMENTO E TOP N (PATTERN CON sorted + lambda)
    # Resituisce 20 collaborazioni in ordine di peso decrescente
    def getTopCollaborations(self):
        # Recupero le collaborazioni, avrei potuto usare anche gli archi del grafo per evitare di ripetere la query
        collabs = DAO.read_all_collaborations(self._dizionario_autori)

        # 🚨 ORDINAMENTO DECRESCENTE CON LAMBDA
        # ⚠️ DA CAMBIARE ALL'ESAME: campo di ordinamento (c.p) e reverse=True/False
        # Le ordino
        sorted_collabs = sorted(collabs, key = lambda c: c.p, reverse = True)

        # Poi prendo le top 20 (⚠️ DA CAMBIARE ALL'ESAME: numero N richiesto)
        top_collabs = []
        for i in range(0, 20):
            top_collabs.append(sorted_collabs[i])

        return top_collabs


    # 🚨 4. COSTRUZIONE GRAFO (APPROCCIO B / PIANO B: SELECT SEMPLICE + LOGICA IN PYTHON)
    # Modo alternativo di costruire il grafo con una query molto più semplice (banale)
    # per gli archi, che estrae tutte le authorship (pubblicazione, autore) dal database
    # e poi costruisce le informazioni sulle collaborazioni in Python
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

        # 🚨 PASSO 1 (RAGGRUPPAMENTO IN DIZIONARIO): {id_gruppo: [lista_oggetti_nodo]}
        # Creo il dizionario authors_by_publication, dove ogni chiave è l'id pubblicazione,
        # e per ogni pubblicazione memorizzo una lista di oggetti di tipo autore
        authors_by_publication = {}
        for row in authorships:
            # ⚠️ DA CAMBIARE ALL'ESAME: nomi colonne della tabella ponte
            publication_id = row['publication_id']
            author_id = row['author_id']
            if publication_id not in authors_by_publication: # Se la lista di autori per quella pubblicazione non c'è ancora
                authors_by_publication[publication_id] = [] # La creo, vuota
            # Poi aggiungo l'autore a quella pubblicazione (per ogni autore)
            authors_by_publication[publication_id].append(self._dizionario_autori[author_id]) # Popolo

        # 🚨 PASSO 2 (DOPPIO CICLO CON j = i + 1 PER EVITARE DUPLICATI E AUTO-ANELLI)
        # Ora costruisco le collaborazioni
        for coauthors in authors_by_publication.values(): # Per lista di autori associata a ciascuna pubblicazione
            for i in range(0, len(coauthors)): # Provo a combinare ogni autore in quella lista ...
                for j in range(i+1, len(coauthors)): # ... con ogni autore in quella lista (evitando di combinare lo stesso autore e facendolo in un solo verso)
                    a1 = coauthors[i]
                    a2 = coauthors[j]
                    # 🚨 PASSO 3 (AGGIUNTA O INCREMENTO PESO SU GRAFO SEMPLICE)
                    if self._grafo.has_edge(a1, a2): # Se c'era già un arco (collaborazione) tra quei due autori, incremento il peso
                        self._grafo[a1][a2]['p'] += 1
                    else:
                        self._grafo.add_edge(a1, a2,p = 1) # Altrimenti la creo con peso 1

        return self._grafo


    # 🚨 5. COMPONENTE CONNESSA CON NETWORKX (SCORCIATOIA)
    # Approccio per calcolare la componente connessa usando l'implementazione
    # della visita in profondità fornita da NetworkX, dfs_tree()
    def calcolaComponenteConnessa(self, nodo_sorgente):

        albero = nx.dfs_tree(self._grafo, nodo_sorgente)
        return albero


    # 🚨 6. VISITA DFS RICORSIVA SCRITTA A MANO (FONDAMENTALE PER LA PARTE 2 D'ESAME!)
    # NOTA: all'esame dovrai aggiungere vincoli su archi/pesi/nodi dentro il ciclo "for vicino in ..."!
    # Approccio basato su una implementazione della visita in profondità
    # seguendo lo pseudocodice mostrato, con soluzione ricorsiva
    def visita_in_profondita_ricorsiva(self, nodo_sorgente):

        visitati = set() # Insieme che uso per tener traccia dei nodi già visitati (evita cicli infiniti)
        elenco_nodi = [] # Lista che terrà in ordine i nodi dell'albero di visita

        # Funzione ricorsiva
        def ricorsione(nodo):

            visitati.add(nodo)
            elenco_nodi.append(nodo)
            # ⚠️ DA CAMBIARE ALL'ESAME: aggiungi qui eventuali condizioni su self._grafo[nodo][vicino]["p"] o sui nodi
            for vicino in self._grafo.neighbors(nodo):
                if vicino not in visitati:
                    ricorsione(vicino)

        # Faccio partire la ricorsione sul nodo sorgente
        ricorsione(nodo_sorgente)

        return elenco_nodi















