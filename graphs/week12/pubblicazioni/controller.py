import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        self._view._lst_result.controls.clear() # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"Numero di nodi: {len(grafo.nodes)}, numero di archi: Numero di nodi: {len(grafo.edges)}"))

        self._view._lst_result.controls.append(ft.Text(f"Lista delle 20 collaborazioni di peso maggiore:"))
        top_collabs = self._model.getTopCollaborations()
        for collab in top_collabs:
            self._view._lst_result.controls.append(ft.Text(f"{collab}"))

        self._view.update_page()



    def handleConnectedComponent(self, e):
        # ======================================================================
        # [PATTERN ESAME] CONTROLLI DI VALIDAZIONE OBBLIGATORI
        # 1. Grafo non ancora creato
        # 2. Input non numerico (try/except int())
        # 3. ID non presente nella Identity Map (_dizionario_autori)
        # ======================================================================
        if self._model._grafo is None:
            self._view.alert("Devi prima creare il grafo!!!")
            return

        testo = self._view._txtAuthorId.value
        try:
            id_autore = int(testo)
        except:
            self._view.alert("Devi inserire un intero!!!")
            return

        if id_autore not in self._model._dizionario_autori:
            self._view.alert("Devi inserire un id valido!!!")
            return

        # [SCORCIATOIA PROF] Salva il nodo sorgente come attributo del Model
        # per non doverlo passare come parametro nella ricorsione
        self._model._nodo_sorgente = self._model._dizionario_autori[id_autore]

        # [VERIFICA ESAME] La componente connessa serve per controllare che il
        # grafo sia costruito correttamente rispetto ai numeri di test del testo
        # Usando la funzione del model che si appoggia a NetworkX
        albero = self._model.calcolaComponenteConnessa(self._model._nodo_sorgente)
        lista = albero.nodes

        # Usando la funzione del model che implemento in modo ricorsivo
        # lista = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)

        self._view._lst_result.controls.clear() # Svuoto la lista
        self._view._lst_result.controls.append(ft.Text(f"Numero di autori nella componente connessa: {len(lista)}"))
        self._view._lst_result.controls.append(ft.Text(f"Autori:"))

        for autore in lista:
            self._view._lst_result.controls.append(ft.Text(f"{autore}"))

        # ======================================================================
        # >>> [ALERT ESAME] POPOLAMENTO DINAMICO DROPDOWN LUN <<<
        # - Abilita solo se la componente ha >= 2 nodi (altrimenti nessun cammino).
        # - Limita il range a max 5 (range(2, min(len(lista), 6))): con lunghezze
        #   maggiori la ricorsione su 20.000 nodi esploderebbe in tempo!
        # - [TRAPPOLA FLET] Le Option vogliono sempre stringhe: str(i).
        # ======================================================================
        # Qui possiamo popolare la dropdown
        if len(lista)>=2:
            self._view._dd_lun.disabled = False
            self._view._dd_lun.options = [ft.dropdown.Option(str(i)) for i in range(2, min(len(lista),6))]
            self._view._btn_calcola_percorso.disabled = False
            self._view._btn_calcola_percorso.bgcolor = "pink"

        self._view.update_page()

    # ==========================================================================
    # [PATTERN PULITO GUI] RESET AUTOMATICO AL CAMBIO INPUT
    # Collegato a on_change di _txtAuthorId: se l'utente cambia autore, disabilita
    # e svuota il dropdown LUN per evitare ricerche con opzioni vecchie/incoerenti.
    # ==========================================================================
    def handleAuthorChanged(self, e):
        # Se cambia l'autore, le opzioni LUN calcolate prima non sono più valide.
        self._view._dd_lun.options.clear()
        self._view._dd_lun.disabled = True
        self._view._btn_calcola_percorso.disabled = True
        self._view._btn_calcola_percorso.bgcolor = "grey"
        self._view.update_page()



    def handleCalcolaPercorso(self, e):

        if self._view._dd_lun.value is None:
            self._view.alert("Seleziona LUN!")
            return

        # [TRAPPOLA FLET] Il .value del Dropdown è sempre str -> convertire con int()
        lunghezza = int(self._view._dd_lun.value)

        self._model._nodo_sorgente = self._model._dizionario_autori[int(self._view._txtAuthorId.value)]

        self._model.calcola_percorso_massimo(lunghezza)

        self._view._lst_result.controls.clear()

        if not self._model._percorso_massimo:
            self._view._lst_result.controls.append(
                ft.Text("Nessun cammino soddisfa i vincoli richiesti")
            )
        else:
            self._view._lst_result.controls.append(
                ft.Text(f"Cammino di peso massimo: {self._model._peso_massimo}")
            )

            for autore in self._model._percorso_massimo:
                self._view._lst_result.controls.append(ft.Text(str(autore)))

        self._view.update_page()
