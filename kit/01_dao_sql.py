from database.DB_connect import DBConnect


class DAO:
    # [QUERY BASE] Legge tutti i nodi; **row richiede colonne SQL == campi dataclass
    @staticmethod
    def read_all_nodi():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute("SELECT id, nome, attributo FROM tabella_nodi ORDER BY id")
                return [row for row in cursor]  # Sostituisci row con Nodo(**row)
            finally:
                cursor.close()
        finally:
            conn.close()

    # [QUERY PARAMETRICA] Virgola obbligatoria nella tupla: (param,)
    @staticmethod
    def read_archi_by_year(year):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT id_1, id_2, distanza, tipo
                           FROM tabella_archi
                           WHERE anno <= %s"""
                cursor.execute(query, (year,))
                return [row for row in cursor]
            finally:
                cursor.close()
        finally:
            conn.close()

    # [SELF-JOIN + COUNT] Archi non orientati da tabella ponte (a1.id < a2.id evita duplicati)
    @staticmethod
    def read_collaborations(id_map):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT a1.author_id AS id1, a2.author_id AS id2, COUNT(*) AS peso
                           FROM authorship a1, authorship a2
                           WHERE a1.publication_id = a2.publication_id
                             AND a1.author_id < a2.author_id
                           GROUP BY a1.author_id, a2.author_id"""
                cursor.execute(query)
                return [(id_map[r["id1"]], id_map[r["id2"]], r["peso"]) for r in cursor]
            finally:
                cursor.close()
        finally:
            conn.close()

    # [OR + COUNT DISTINCT + HAVING] Nodi coinvolti in ingresso/uscita con >= x entita distinte
    @staticmethod
    def read_nodi_filtrati(x, id_map):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT f.id_fase, COUNT(DISTINCT t.id_ufficio) AS num_uffici
                           FROM fasi f, transizioni t
                           WHERE f.id_fase = t.id_fase_origine OR f.id_fase = t.id_fase_destinazione
                           GROUP BY f.id_fase
                           HAVING num_uffici >= %s"""
                cursor.execute(query, (x,))
                return [id_map[r["id_fase"]] for r in cursor]
            finally:
                cursor.close()
        finally:
            conn.close()

    # [GROUP BY + MAX] Archi orientati pesati senza creare DTO (restituisce tuple)
    @staticmethod
    def read_archi_max_peso():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT id_origine, id_destinazione, MAX(tempo_ore) AS peso
                           FROM transizioni
                           GROUP BY id_origine, id_destinazione"""
                cursor.execute(query)
                return [(r["id_origine"], r["id_destinazione"], float(r["peso"])) for r in cursor]
            finally:
                cursor.close()
        finally:
            conn.close()

    # [MAPPA ID -> SET] Attributi multipli per nodo (es. paesi per autore)
    @staticmethod
    def read_attributi_per_nodo():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor()
            try:
                query = """SELECT DISTINCT ai.author_id, i.country_code
                           FROM authorship_institutions ai, institutions i
                           WHERE i.institution_id = ai.institution_id"""
                cursor.execute(query)
                mappa = {}
                for nodo_id, codice in cursor:
                    mappa.setdefault(nodo_id, set()).add(codice)
                return mappa
            finally:
                cursor.close()
        finally:
            conn.close()
