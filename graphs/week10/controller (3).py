import flet as ft
import networkx as nx

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model


    # 🚨 1. GESTIONE PULSANTE "CREA GRAFO"
    def handle_crea_grafo(self, e):
        # ⚠️ DA CAMBIARE ALL'ESAME: se c'è un input (anno/soglia), validalo qui prima di chiamare crea_grafo
        self._model.crea_grafo()
        # Qui in self._model.grafo ho il grafo creato
        print(self._model.grafo)

        # 🚨 2. STAMPA RISULTATI NELLA LISTVIEW
        # Mostro le informazioni nella GUI
        self._view._lst_results.controls.clear()
        self._view._lst_results.controls.append(ft.Text(f"# nodi {len(self._model.grafo.nodes)}, #archi {len(self._model.grafo.edges)}"))

        # ⚠️ DA CAMBIARE ALL'ESAME: adatta la stampa ai dettagli richiesti dalla traccia
        self._view._lst_results.controls.append(ft.Text("********* Nodi *********"))
        for nodo in self._model.grafo.nodes:
            self._view._lst_results.controls.append(ft.Text(f"{nodo}"))

        self._view._lst_results.controls.append(ft.Text("\n********* Archi *********"))
        for arco in self._model.grafo.edges:
            self._view._lst_results.controls.append(ft.Text(f"{arco[0]} - {arco[1]}"))

        # 🚨 3. RIABILITAZIONE CONTROLLI PARTE 2 (solo dopo aver creato il grafo)
        self._view._dd_luogo.disabled = False
        self._view._btn_va.disabled = False
        self._view._btn_vp.disabled = False

        self._view.update_page()


    # 🚨 4. POPOLAMENTO DROPDOWN (pattern riutilizzabile passando la dd come parametro)
    def populate_dropdown(self, dd):
        luoghi = self._model.get_luoghi() # ⚠️ DA CAMBIARE ALL'ESAME: o self._model.grafo.nodes
        for luogo in luoghi:
            # NOTA: key = ID del nodo, text = stringa mostrata all'utente
            dd.options.append(ft.dropdown.Option(key=luogo.id, text=luogo.nome))


    # 🚨 5. VISITA IN AMPIEZZA (BFS) CON NETWORKX
    def handle_visita_ampiezza(self, e):

        # Controllo selezione dal dropdown + alert
        id_luogo_selezionato = self._view._dd_luogo.value
        print(id_luogo_selezionato)
        if id_luogo_selezionato is None:
            self._view.alert("Seleziona una luogo")
            return

        # NOTA: il value del dropdown è una stringa -> converti sempre con int() prima di cercare nella id_map!
        luogo_sorgente = self._model.dizionario_luoghi[int(id_luogo_selezionato)]
        # 🚨 nx.bfs_tree restituisce un albero (DiGraph) dei cammini minimi non pesati
        albero = nx.bfs_tree(self._model.grafo, luogo_sorgente)
        print(albero)

        # Mostro le informazioni nella GUI
        self._view._lst_results.controls.clear()
        self._view._lst_results.controls.append(ft.Text(f"# nodi {len(albero.nodes)}, #archi {len(albero.edges)}"))

        self._view._lst_results.controls.append(ft.Text("********* Nodi *********"))
        for nodo in albero.nodes:
            self._view._lst_results.controls.append(ft.Text(f"{nodo}"))

        self._view._lst_results.controls.append(ft.Text("\n********* Archi *********"))
        for arco in albero.edges:
            self._view._lst_results.controls.append(ft.Text(f"{arco[0]} - {arco[1]}"))

        self._view.update_page()


    # 🚨 6. VISITA IN PROFONDITÀ (DFS) CON NETWORKX
    def handle_visita_profondita(self, e):
        id_luogo_selezionato = self._view._dd_luogo.value
        print(id_luogo_selezionato)
        if id_luogo_selezionato is None:
            self._view.alert("Seleziona una luogo")
            return

        luogo_sorgente = self._model.dizionario_luoghi[int(id_luogo_selezionato)]
        # 🚨 nx.dfs_tree restituisce un albero (DiGraph) di visita in profondità
        albero = nx.dfs_tree(self._model.grafo, luogo_sorgente)
        print(albero)
