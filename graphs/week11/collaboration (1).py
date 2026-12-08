from dataclasses import dataclass
from model.author import Author

# 🚨 CLASSE ARCO CON PATTERN ORM (Object Relational Mapping)
# ⚠️ DA CAMBIARE ALL'ESAME: nome classe, tipo dei nodi e attributo peso
@dataclass
class Collaboration:
    a1 : Author # Object Relational Mapping (ORM), anziché memorizzare
    a2 : Author # l'id dell'autore, memorizzo direttamente l'oggetto Author
    p : int

    # ⚠️ DA CAMBIARE ALL'ESAME: formato di stampa dell'arco/collaborazione
    def __str__(self):
        return f'{self.a1} - {self.a2}: {self.p}'
