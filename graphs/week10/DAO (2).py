from database.DB_connect import DBConnect

class DAO:
    # 🚨 STRUTTURA STANDARD QUERY DAO (try/finally per chiudere sempre cursore e connessione)
    @staticmethod
    def read_all_luoghi(): # ⚠️ DA CAMBIARE ALL'ESAME: nome metodo e parametri
        conn = DBConnect.get_connection()
        try:
            # NOTA: con dictionary=True ogni row è un dizionario (es. row["id"])
            cursor = conn.cursor(dictionary=True)
            try:
                # ⚠️ DA CAMBIARE ALL'ESAME: query SQL
                cursor.execute("SELECT id, nome, tipo, quota_m FROM luogo ORDER BY id")
                result = []
                for row in cursor:
                    # ⚠️ DA CAMBIARE ALL'ESAME: istanzia qui l'oggetto DTO (es. Luogo(**row))
                    result.append(row)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()
