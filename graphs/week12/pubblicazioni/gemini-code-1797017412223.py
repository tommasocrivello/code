from dataclasses import dataclass
from Pubblicazioni.model.author import Author

# ==============================================================================
# [DTO ARCO DEL GRAFO - APPROCCIO ORM]
# [NOTA PROF] All'esame creare questa classe NON è obbligatorio: se hai fretta
# puoi restituire direttamente tuple (id1, id2, p) dal DAO (come in 'Pratiche')
# e risparmiare 4-5 minuti. Qui è mostrato l'approccio pulito a oggetti (ORM).
# ==============================================================================
@dataclass
class Collaboration:
    a1 : Author # Object Relational Mapping (ORM), anziché memorizzare
    a2 : Author # l'id dell'autore, memorizzo direttamente l'oggetto Author
    p : int

    def __str__(self):
        return f'{self.a1} - {self.a2}: {self.p}'