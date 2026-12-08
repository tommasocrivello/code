from database.DAO import DAO
from model.model import Model

# 🚨 FILE DI TEST RAPIDO PER IL MODEL (per verificare nodi/archi in console senza avviare Flet!)
model = Model()

# Test approccio 1 (query SQL con self-join + group by)
model.createGraph()
print(model._grafo)

#collaborations = DAO.read_all_collaborations(model._dizionario_autori)
#for collaboration in collaborations:
#    print(collaboration)

# Test approccio 2 (SELECT semplice + costruzione in Python)
# NOTA: se self._grafo è già stato creato sopra, createGraphWithSimpleSQL restituisce quello vecchio finché non commenti la riga sopra!
model.createGraphWithSimpleSQL()
print(model._grafo)
