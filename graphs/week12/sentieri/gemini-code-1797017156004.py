from database.DB_connect import DBConnect
from model.luogo import Luogo
from model.sentiero import Sentiero

class DAO:

    # ==========================================================================
    # [PATTERN ESAME] DAO PULITO A 2 QUERY
    # Il prof ha eliminato le query lente/ridondanti e lasciato solo la versione
    # ottimale: 1 query per tutti i nodi + 1 query per tutti gli archi in un colpo solo.
    # ==========================================================================
    @staticmethod
    def read_all_luoghi():
        conn = DBConnect.get_connection()
        try:
            # [NOTA] dictionary=True permette di accedere alle colonne per nome (row["id"])
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT id, nome, tipo, quota_m FROM luogo ORDER BY id")
                result = []
                for row in cursor:
                    luogo = Luogo(row["id"], row["nome"], row["tipo"], row["quota_m"])
                    result.append(luogo)
                    #result.append(row)
                return result
            finally:
                cursor.close()  # [REGOLA] Chiudere sempre cursor e conn nei blocchi finally
        finally:
            conn.close()

    @staticmethod
    def read_all_sentieri():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT id, id_luogo_1, id_luogo_2, nome, lunghezza_km, difficolta 
                           FROM sentiero"""
                cursor.execute(query)
                result = []
                for row in cursor:
                    # ==========================================================
                    # [SCORCIATOIA PYTHON] **row (unpacking dizionario)
                    # Funziona SOLO se i nomi delle colonne nella SELECT
                    # coincidono esattamente con gli attributi della dataclass Sentiero!
                    # ==========================================================
                    sentiero = Sentiero(**row)
                    result.append(sentiero)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()