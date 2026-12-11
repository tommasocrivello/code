import flet as ft

class View:
    def __init__(self, page):
        self._page = page
        self._page.title = "Sentieri - grafo e visite"
        self._page.scroll = ft.ScrollMode.AUTO
        self._controller = None

        # ======================================================================
        # [PATTERN ESAME] CONTROLLI INIZIALMENTE DISABILITATI (disabled=True)
        # Il prof ha evidenziato: all'esame la GUI è già pronta al 95%, ma se
        # devi aggiungere un Dropdown o un Button nuovo (come _dd_luogo_arrivo),
        # copialo da uno esistente e ricordati di riabilitarlo nel Controller!
        # ======================================================================
        self._dd_luogo_partenza = ft.Dropdown(label="Luogo di partenza", width=350, disabled = True)
        self._dd_luogo_arrivo = ft.Dropdown(label="Luogo di arrivo", width=350, disabled = True)
        self._lst_results = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=False)

    def set_controller(self, controller):
        self._controller = controller

    def load_interface(self):
        # ======================================================================
        # [ALERT COLLEGAMENTO] on_click -> HANDLER DEL CONTROLLER
        # I pulsanti vanno creati QUI (in load_interface) e NON in __init__,
        # perché in __init__ self._controller è ancora None!
        # ======================================================================
        self._btn_va = ft.Button("Visita in ampiezza", on_click=self._controller.handle_visita_ampiezza, disabled=True)
        self._btn_vp = ft.Button("Visita in profondità", on_click=self._controller.handle_visita_profondita, disabled=True)
        self._btn_cm = ft.Button("Cammino minimo", on_click=self._controller.handle_cammino_minimo, disabled=True)

        self._page.add(
            ft.Text("Rete dei sentieri", size=26, weight=ft.FontWeight.BOLD),
            ft.Text("Costruisci il grafo, scegli un luogo e visita i luoghi raggiungibili."),
            ft.Row([ft.Button("Crea grafo", on_click=self._controller.handle_crea_grafo)],
                   wrap=True),
            ft.Row([self._dd_luogo_partenza, self._btn_va, self._btn_vp], wrap=True),
            # [MODIFICA PARTE 3] Nuova riga aggiunta per luogo di arrivo + Cammino minimo
            ft.Row([self._dd_luogo_arrivo, self._btn_cm], wrap=True),
            self._lst_results)

        # ======================================================================
        # [PATTERN RIUSABILE] Popolo entrambi i Dropdown richiamando lo stesso
        # metodo del Controller passando il controllo da riempire come parametro.
        # ======================================================================
        self._controller.populate_dropdown(self._dd_luogo_partenza)
        self._controller.populate_dropdown(self._dd_luogo_arrivo)

        self.update_page()

    def update_page(self):
        # [ALERT FLET] Va chiamato ogni volta che modifichi la UI (abilitazioni, testi, ecc.)
        self._page.update()

    def alert(self, msg):
        # Helper per mostrare errori di validazione all'utente
        self._page.open(ft.AlertDialog(title=ft.Text(msg)))
