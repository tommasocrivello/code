from dataclasses import dataclass

# ==============================================================================
# [DTO NODO DEL GRAFO]
# Rappresenta un vertice del grafo (tabella 'luogo' del DB).
# ==============================================================================
@dataclass
class Luogo:
    id : int
    nome : str
    tipo : str
    quota_m : int

    def __str__(self):
        return f"{self.id} {self.nome} {self.tipo} {self.quota_m} m"

    # ==========================================================================
    # >>> [ALERT OBBLIGATORIO NETWORKX] <<<
    # Senza __hash__, Python NON può usare gli oggetti Luogo come nodi del grafo
    # (né dentro un set o come chiavi di un dizionario): lancia TypeError!
    # ==========================================================================
    # Questa per poter usare i luoghi come nodi del grafo
    def __hash__(self):
        return hash(self.id)