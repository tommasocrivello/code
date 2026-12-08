from dataclasses import dataclass

# 🚨 1. CLASSE NODO (DTO mappato 1:1 sulla tabella dei nodi nel DB)
# ⚠️ DA CAMBIARE ALL'ESAME: nome classe e attributi (devono coincidere con i nomi delle colonne SQL!)
@dataclass
class Author:
   author_id : int
   name : str

   # ⚠️ DA CAMBIARE ALL'ESAME: formato di stampa richiesto nella ListView
   def __str__(self):
       return f"{self.name} ({self.author_id})"

   # 🚨 OBBLIGATORIO: senza __hash__ l'oggetto NON può essere usato come nodo in NetworkX o dentro un set()!
   # ⚠️ DA CAMBIARE ALL'ESAME: usa sempre la chiave primaria della tabella
   def __hash__(self):
       return hash(self.author_id)

   # 🚨 OPZIONALE: permette di ordinare una lista di oggetti direttamente con sorted(authors) senza lambda
   # ⚠️ DA CAMBIARE ALL'ESAME: campo su cui ordinare
   def __lt__(self, other):
       return self.author_id < other.author_id

