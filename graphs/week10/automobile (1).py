
class Automobile:
    def __init__(self, t, m, c):
        self._targa = t
        self._modello = m
        self.colore = c

    # NOTA: in un progetto reale __str__ deve fare return f"...", non print(...)
    def __str__(self):
        print(self._targa)

    # 🚨 OBBLIGATORIO: senza __hash__ l'oggetto non può essere usato come nodo in NetworkX!
    # ⚠️ DA CAMBIARE ALL'ESAME: usa sempre la chiave primaria della tabella (es. self.id)
    # Serve questo metodo per poter usare Automobile come nodo di un grafo
    def __hash__(self):
        return hash(self._targa)
