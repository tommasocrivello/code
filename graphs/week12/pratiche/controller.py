import flet as ft
import mysql.connector

# ==============================================================================
# [STRUTTURA TIPICA D'ESAME] CONTROLLER VUOTO CON I 3 HANDLER GIÀ COLLEGATI
# I 3 metodi corrispondono ai 3 pulsanti della View:
# 1. handle_analizzaProcesso -> Parte 1 (Crea DiGraph + popola/abilita Dropdown)
# 2. handle_fasiSuccessive   -> Verifica Parte 1 (stampa neighbors della fase)
# 3. handle_cercaIter        -> Parte 2 (Ricorsione: cammino massimo <= T archi)
# ==============================================================================
class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_analizzaProcesso(self, e):
        # [DA IMPLEMENTARE]
        # 1. Leggi self._view.txtNumUfficiMinimo.value -> cast a int(x) con try/except!
        # 2. Chiama self._model.crea_grafo(x) e stampa numero nodi/archi in txt_result.
        # 3. Popola entrambe le dropdown (ddFasePartenza e ddFaseArrivo) con
        #    ft.dropdown.Option(key=str(f.id_fase), text=str(f)).
        # 4. Abilita controlli: ddFasePartenza, ddFaseArrivo, btnFasiSuccessive,
        #    txtNumPassaggiMassimo, btnCercaIter (.disabled = False).
        # 5. Chiama self._view.update_page() (aggiorna anche i colori dei bottoni!).
        pass

    def handle_fasiSuccessive(self, e):
        # [DA IMPLEMENTARE - VERIFICA COSTRUZIONE GRAFO]
        # >>> [TRAPPOLA FLET VISTA IN AULA] <<<
        # self._view.ddFasePartenza.value è una STRINGA!
        # Converti SEMPRE con int(...) prima di fare lookup nella id_map!
        # Su un DiGraph, self._model.grafo.neighbors(fase) restituisce SOLO i successori uscenti.
        pass

    def handle_cercaIter(self, e):
        # [DA IMPLEMENTARE - PARTE 2]
        # 1. Leggi fase partenza, fase arrivo (convertite con int()) e T (int).
        # 2. [SCORCIATOIA PROF] Salva partenza/arrivo nel Model o passali al metodo
        #    self._model.cerca_percorso_massimo(t).
        # 3. Stampa percorso e durata massima in self._view.txt_result + update_page().
        pass
