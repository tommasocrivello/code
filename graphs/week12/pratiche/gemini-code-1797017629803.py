import flet as ft

AZZURRO = "#4AADE0"
AZZURRO_CHIARO = "#EAF6FF"
GRIGIO_DISABILITATO = "#D9E3EA"

# ==============================================================================
# [STRUTTURA TIPICA D'ESAME] VIEW GIÀ COMPLETA AL 100%
# Nota i nomi esatti degli attributi da usare nel Controller:
# - txtNumUfficiMinimo, btnAnalizzaProcesso
# - ddFasePartenza, ddFaseArrivo, btnFasiSuccessive
# - txtNumPassaggiMassimo, btnCercaIter
# - txt_result (ListView)
# ==============================================================================
class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._page.title = "Pratiche amministrative"
        self._page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._controller = None

    def set_controller(self, controller):
        self._controller = controller

    def load_interface(self):
        self._page.controls.append(ft.Text("Pratiche amministrative", size=24, color=AZZURRO))

        self.txtNumUfficiMinimo = ft.TextField(
            label="Numero minimo di uffici (x)", width=250,
             border_color=AZZURRO,
        )
        self.btnAnalizzaProcesso = ft.ElevatedButton(
            text="Analizza processo",
            on_click=self._controller.handle_analizzaProcesso,
        )
        self._page.controls.append(ft.Row(
            [self.txtNumUfficiMinimo, self.btnAnalizzaProcesso],
            alignment=ft.MainAxisAlignment.CENTER,
            wrap=True,
        ))

        # [ALERT] Controlli disabilitati all'avvio: vanno abilitati nel Controller
        # dentro handle_analizzaProcesso dopo aver creato il grafo!
        self.ddFasePartenza = ft.Dropdown(
            label="Fase di partenza", width=300, border_color=AZZURRO, disabled=True
        )
        self.ddFaseArrivo = ft.Dropdown(
            label="Fase di destinazione", width=300, border_color=AZZURRO, disabled=True
        )
        self.btnFasiSuccessive = ft.ElevatedButton(
            text="Fasi successive", disabled=True,
            on_click=self._controller.handle_fasiSuccessive,
        )
        self._page.controls.append(ft.Row(
            [self.ddFasePartenza, self.ddFaseArrivo, self.btnFasiSuccessive],
            alignment=ft.MainAxisAlignment.CENTER,
            wrap=True,
        ))

        self.txtNumPassaggiMassimo = ft.TextField(
            label="Numero massimo di passaggi (t)", width=290, border_color=AZZURRO, disabled=True
        )
        self.btnCercaIter = ft.ElevatedButton(
            text="Cerca percorso", disabled=True,
            on_click=self._controller.handle_cercaIter,
        )
        self._page.controls.append(ft.Row(
            [self.txtNumPassaggiMassimo, self.btnCercaIter],
            alignment=ft.MainAxisAlignment.CENTER,
            wrap=True,
        ))

        self.txt_result = ft.ListView(expand=True, spacing=10, padding=20)
        self._page.controls.append(self.txt_result)
        self.update_page()

    # [HELPER ESAME] Usa questo metodo per mostrare errori di input all'utente
    def create_alert(self, message):
        self._page.open(ft.AlertDialog(title=ft.Text(message)))

    def update_page(self):
        # [COMODITÀ] Aggiorna automaticamente i colori dei pulsanti in base a .disabled
        # Anche dopo che il controller abilita un pulsante, il suo colore
        # segue lo stato effettivo: quelli disabilitati restano riconoscibili.
        for pulsante in (
            self.btnAnalizzaProcesso, self.btnFasiSuccessive, self.btnCercaIter
        ):
            pulsante.bgcolor = GRIGIO_DISABILITATO if pulsante.disabled else AZZURRO
            pulsante.color = "#637584" if pulsante.disabled else "#FFFFFF"
        self._page.update()