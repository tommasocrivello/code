from dataclasses import dataclass
from datetime import time


# [DTO NODO] __hash__ e __eq__ obbligatori per usare l'oggetto come nodo NetworkX
@dataclass
class Nodo:
    id: int
    nome: str
    attributo: str

    def __eq__(self, other):
        return isinstance(other, Nodo) and self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __lt__(self, other):
        return self.id < other.id

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.attributo})"


# [DTO ARCO ORM] Opzionale all'esame: in alternativa restituisci tuple (id1, id2, peso) dal DAO
@dataclass
class Arco:
    u: Nodo
    v: Nodo
    peso: float

    def __str__(self):
        return f"{self.u} -> {self.v} [peso: {self.peso:.2f}]"


# [DTO ARCO GREZZO] Utile se leggi tutta la tabella con SELECT * e **row
@dataclass
class Rotta:
    id: int
    id_nodo1: int
    id_nodo2: int
    distanza: float  # [DECIMAL] In Python converti sempre con float(r.distanza)
    tipo: str
    durata: time
    anno: int

    def __eq__(self, other):
        return isinstance(other, Rotta) and self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return f"[{self.id}] {self.id_nodo1}-{self.id_nodo2} ({self.distanza} km)"
