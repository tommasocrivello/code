from database.DB_connect import DBConnect
from model.author import Author
from model.collaboration import Collaboration


class DAO:

    # 🚨 1. LETTURA DI TUTTI I NODI
    # ⚠️ DA CAMBIARE ALL'ESAME: nome metodo, tabella SQL e classe Nodo
    @staticmethod
    def read_all_authors():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        # ⚠️ DA CAMBIARE ALL'ESAME: query sulla tabella nodi
        query = """SELECT * FROM authors""" #ORDER BY author_id
        cursor.execute(query)

        result = []
        for row in cursor:
            # NOTA: Author(**row) funziona SOLO se i nomi degli attributi della dataclass coincidono con le colonne SQL!
            a = Author(**row)  #Author(row["author_id"], row["name"])
            result.append(a)

        # NOTA: buona pratica d'esame -> chiudi sempre cursor.close() e conn.close() in un blocco try/finally!
        return result



    # 🚨 2. APPROCCIO SQL: SELF-JOIN + CONTEGGIO PESO IN UNA SOLA QUERY (PATTERN D'ESAME CONSIGLIATO)
    # ⚠️ DA CAMBIARE ALL'ESAME: nomi tabelle, colonne di join, condizione (< per grafo non orientato, != per orientato)
    @staticmethod
    def read_all_collaborations(dizionario_autori):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        # 🚨 SELF-JOIN CLASSICO:
        # - a1.publication_id = a2.publication_id -> condizione che lega i due nodi
        # - a1.author_id < a2.author_id           -> elimina auto-anelli e duplicati andata/ritorno (u,v)/(v,u)
        # - count(*) AS p + GROUP BY              -> calcola il peso dell'arco e rinomina le colonne con AS
        query =  """SELECT a1.author_id AS id1, a2.author_id AS id2, count(*) AS p
                    FROM authorship a1, authorship a2
                    WHERE a1.publication_id = a2.publication_id 
                    AND a1.author_id < a2.author_id
                    GROUP BY a1.author_id, a2.author_id """
        cursor.execute(query)

        result = []
        for row in cursor:
            # 🚨 PATTERN ORM: trasformo subito gli ID negli oggetti nodo usando la id_map passata dal Model
            autore1 = dizionario_autori[row["id1"]]
            autore2 = dizionario_autori[row["id2"]]
            c = Collaboration(autore1, autore2, row["p"])
            result.append(c)

        return result



    # 🚨 3. APPROCCIO SOLO PYTHON (PIANO B ALL'ESAME): SELECT SEMPLICE SENZA JOIN/GROUP BY
    # NOTA: se la query SQL ti blocca all'esame, tira fuori le righe grezze qui e raggruppale in Python nel Model!
    @staticmethod
    def read_all_authorships():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        # ⚠️ DA CAMBIARE ALL'ESAME: tabella relazione e due colonne chiave
        query = """SELECT publication_id, author_id FROM authorship"""
        cursor.execute(query)

        result = []
        for row in cursor:
            result.append(row)

        return result
