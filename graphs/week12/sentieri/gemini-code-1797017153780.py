from dataclasses import dataclass


# ==============================================================================
# [DTO ARCO DEL GRAFO]
# Rappresenta un collegamento tra due luoghi (tabella 'sentiero' del DB).
# [NOTA ESAME] Non serve __hash__ perché i Sentieri NON sono nodi del grafo:
# vengono usati solo per leggere id_luogo_1, id_luogo_2, lunghezza_km e difficolta
# e costruire gli archi con add_edge(u, v, ...).
# ==============================================================================
@dataclass
class Sentiero:
    id : int
    id_luogo_1 : int
    id_luogo_2 : int
    nome : str
    lunghezza_km : float
    difficolta : str

    def __str__(self):
        return f"{self.id} {self.id_luogo_1} {self.id_luogo_2} {self.nome}"