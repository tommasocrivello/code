from dataclasses import dataclass

# ==============================================================================
# [DTO NODO DEL GRAFO]
# Rappresenta una fase amministrativa (tabella 'fasi' del DB).
# ==============================================================================
@dataclass
class Fase:
    id_fase: int
    nome: str

    def __str__(self):
        return f"{self.id_fase} - {self.nome}"

    # >>> [ALERT OBBLIGATORIO NETWORKX] <<<
    # Necessario per inserire oggetti Fase come nodi in nx.DiGraph()
    # e per poterli usare come chiavi di dizionari / elementi di set.
    def __hash__(self):
        return hash(self.id_fase)