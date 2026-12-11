from dataclasses import dataclass

# ==============================================================================
# [DTO NODO DEL GRAFO]
# Rappresenta un autore (tabella 'authors').
# ==============================================================================
@dataclass
class Author:
   author_id : int
   name : str

   def __str__(self):
       return f"{self.name} ({self.author_id})"

   # >>> [ALERT OBBLIGATORIO NETWORKX] <<<
   # Indispensabile per usare oggetti Author come nodi del grafo e dentro i set.
   def __hash__(self):
       return hash(self.author_id)

   # [UTILE PER ORDINAMENTO] Permette sorted(lista_autori) senza scrivere una lambda
   def __lt__(self, other):
       return self.author_id < other.author_id