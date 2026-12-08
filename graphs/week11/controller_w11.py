import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    # 🚨 1. GESTIONE PULSANTE "CREA GRAFO" (PARTE 1 D'ESAME)
    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear() # Svuoto la lista
        # NOTA: piccolo refuso del prof nella stringa ("numero di archi: Numero di nodi:") -> fai attenzione alle label!
        self._view._lst_result.controls.append(ft.Text(f"Numero di nodi: {len(grafo.nodes)}, numero di archi: Numero di nodi: {len(grafo.edges)}"))

        # ⚠️ DA CAMBIARE ALL'ESAME: stampa extra richiesta dalla traccia (es. top 20, gradi, componenti connesse)
        self._view._lst_result.controls.append(ft.Text(f"Lista delle 20 collaborazioni di peso maggiore:"))
        top_collabs = self._model.getTopCollaborations()
        for collab in top_collabs:
            self._view._lst_result.controls.append(ft.Text(f"{collab}"))

        self._view.update_page()




    # 🚨 2. GESTIONE PULSANTE PARTE 2 + I 3 CONTROLLI OBBLIGATORI DI VALIDAZIONE CON ALERT!
    def handleConnectedComponent(self, e):

        # 🚨 CONTROLLO 1: il grafo è stato creato?
        if self._model._grafo is None:
            self._view.alert("Devi prima creare il grafo!!!")
            return

        # 🚨 CONTROLLO 2: l'input inserito nel TextField è un intero valido?
        testo = self._view._txtAuthorId.value
        try:
            id_autore = int(testo)
        except:
            self._view.alert("Devi inserire un intero!!!")
            return

        # 🚨 CONTROLLO 3: l'ID inserito esiste davvero nella id_map?
        if id_autore not in self._model._dizionario_autori:
            self._view.alert("Devi inserire un id valido!!!")
            return


        # NOTA: qui il prof aveva lasciato 19781 hardcoded per test in aula -> all'esame usa sempre [id_autore]!
        nodo_sorgente = self._model._dizionario_autori[19781]

        # 🚨 CONFRONTO TRA I DUE METODI DEL MODEL (NetworkX vs DFS ricorsiva)
        # Usando la funzione del model che si appoggia a NetworkX
        albero = self._model.calcolaComponenteConnessa(nodo_sorgente)
        lista = albero.nodes

        # Usando la funzione del model che implemento in modo ricorsivo
        lista = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)

        # 🚨 3. STAMPA RISULTATI NELLA LISTVIEW
        self._view._lst_result.controls.clear() # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"Numero di autori nella componente connessa: {len(lista)}"))
        self._view._lst_result.controls.append(ft.Text(f"Autori:"))

        for autore in lista:
            self._view._lst_result.controls.append(ft.Text(f"{autore}"))

        self._view.update_page()






