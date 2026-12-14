import flet as ft


# ==============================================================================
# [VIEW PATTERNS] Crea i bottoni in load_interface() (in __init__ controller e None!)
# ==============================================================================
class ViewTemplate:
    def __init__(self, page: ft.Page):
        self._page = page
        self._controller = None

    def set_controller(self, controller):
        self._controller = controller

    def load_interface(self):
        self.txt_input = ft.TextField(label="Valore", width=200)
        self.dd_nodo = ft.Dropdown(label="Seleziona nodo", width=300, disabled=True)
        self.btn_azione = ft.Button("Esegui", on_click=self._controller.handle_azione, disabled=True)
        self.lst_result = ft.ListView(expand=1, spacing=10, padding=20)
        self._page.add(ft.Row([self.txt_input, self.dd_nodo, self.btn_azione]), self.lst_result)
        self._page.update()

    def show_alert(self, msg: str):
        self._page.show_dialog(ft.AlertDialog(title=ft.Text(msg)))  # Flet 1.x (su 0.2x: self._page.open(...))


# ==============================================================================
# [CONTROLLER PATTERNS] Validazione, cast int(), abilitazione controlli, stampa cammini
# ==============================================================================
class ControllerTemplate:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    # [VALIDAZIONE INT/FLOAT + RANGE]
    def _leggi_intero(self, campo_txt, minimo=None, massimo=None):
        try:
            val = int(campo_txt.value)  # Usa float() per soglie decimali
        except (ValueError, TypeError):
            self._view.show_alert("Inserisci un valore numerico valido.")
            return None
        if (minimo is not None and val < minimo) or (massimo is not None and val > massimo):
            self._view.show_alert(f"Valore fuori intervallo ({minimo}-{massimo}).")
            return None
        return val

    # [POPOLA DROPDOWN] key e text sempre convertiti in str()
    def populate_dropdown(self, dd, lista_oggetti):
        dd.options.clear()
        for obj in lista_oggetti:
            dd.options.append(ft.dropdown.Option(key=str(obj.id), text=str(obj)))
        dd.value = None
        dd.disabled = False

    # [LETTURA DROPDOWN] .value e SEMPRE una stringa -> cast con int() prima del lookup!
    def handle_azione(self, e):
        if self._view.dd_nodo.value is None:
            self._view.show_alert("Seleziona prima un elemento dal menu.")
            return
        id_scelto = int(self._view.dd_nodo.value)  # [CAST INT]
        nodo = self._model._id_map[id_scelto]

        # [STAMPA CAMMINO PESATO]
        percorso, peso_tot = self._model.cerca(nodo)
        self._view.lst_result.controls.clear()
        if not percorso:
            self._view.lst_result.controls.append(ft.Text("Nessun percorso valido trovato."))
        else:
            for i in range(len(percorso) - 1):
                u, v = percorso[i], percorso[i + 1]
                w = self._model.G[u][v]["weight"]
                self._view.lst_result.controls.append(ft.Text(f"{u} --> {v} [peso: {w:.2f}]"))
            self._view.lst_result.controls.append(ft.Text(f"Peso totale: {peso_tot:.2f}"))
        self._view.page.update()  # [UPDATE] Obbligatorio a fine handler
