from Pratiche.database.DB_connect import DBConnect
from Pratiche.model.fase import Fase
# [NOTA PROF] All'esame la classe Transizione NON è obbligatoria: per gli archi
# puoi restituire direttamente tuple (id_origine, id_destinazione, tempo_max)
# risparmiando 4-5 minuti di codice!
from Pratiche.model.transizione import Transizione

class DAO:
    # ==========================================================================
    # [QUERY BASE FORNITA] Carica tutte le 30 fasi (serve per costruire la id_map)
    # ==========================================================================
    @staticmethod
    def getAllFasi():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id_fase, nome FROM fasi ORDER BY nome")
            result = []
            for row in cursor:
                fase = Fase(**row)
                result.append(Fase(**row))
            return result
        finally:
            cursor.close()
            conn.close()

    # ==========================================================================
    # [DA AGGIUNGERE - QUERY 1: NODI FILTRATI (SQL AVANZATA)]
    # Fasi coinvolte (origine OR destinazione) in almeno x uffici DISTINTI:
    #   SELECT f.id_fase, COUNT(DISTINCT t.id_ufficio) AS num_uffici
    #   FROM fasi f, transizioni t
    #   WHERE f.id_fase = t.id_fase_origine OR f.id_fase = t.id_fase_destinazione
    #   GROUP BY f.id_fase
    #   HAVING num_uffici >= %s
    # [ALERT TUPLA] cursor.execute(query, (x,)) -> virgola obbligatoria!
    # [CONSIGLIO PROF] Se ti blocchi con HAVING/DISTINCT, fai SELECT semplice e filtra in Python.
    #
    # [DA AGGIUNGERE - QUERY 2: ARCHI PESATI (SENZA DTO)]
    #   SELECT id_fase_origine, id_fase_destinazione, MAX(tempo_ore) AS tempo_max
    #   FROM transizioni
    #   GROUP BY id_fase_origine, id_fase_destinazione
    # Restituisci direttamente tuple (row["id_fase_origine"], row["id_fase_destinazione"], row["tempo_max"]).
    # ==========================================================================