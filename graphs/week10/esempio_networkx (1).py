import networkx as nx
from automobile import Automobile

import matplotlib.pyplot as plt

# 🚨 1. CREAZIONE DEL GRAFO
# ⚠️ DA CAMBIARE ALL'ESAME: scegli nx.Graph() (non orientato) o nx.DiGraph() (orientato)
# Creo il mio oggetto grafo
#g = nx.Graph() # Simple graph, un solo arco tra i nodi
g = nx.DiGraph() # Simple graph, un solo arco tra i nodi

# 🚨 2. AGGIUNTA NODI E ARCHI (anche pesati)
g.add_node(1)
g.add_node(2)

g.add_edge(1, 2)
# NOTA: add_edge crea automaticamente il nodo 3 anche se non era stato aggiunto prima!
g.add_edge(1, 3, peso = 5)

g.add_node("pippo")

# 🚨 3. OGGETTI CUSTOM COME NODI (richiede __hash__ nella classe!)
# Posso usare come nodi qualsiasi oggetto ...
# ... purché sia hashable (quindi implementi __hash()__
#auto = Automobile("FJ198CV", "Bianco", "Nero")
#g.add_node(auto)

print(g)

# 🚨 4. ACCESSO AI DATI (Il grafo è un dizionario di dizionari di dizionari)
print(g[1]) # Un dizionario dei nodi connessi a 1

print(g[1][3]) # Un arco

print(g[1][3]["peso"]) # Il peso dell'arco da 1 a 3

g.add_edge(2,1)

# 🚨 5. LETTURA NODI, ARCHI E CONTROLLI DI APPARTENENZA
# Archi
nodi = g.nodes
print(nodi)
archi = g.edges
print(archi)

if 7 in g.nodes:
    print("Nodo presente")
else:
    print("Nodo assente")

for n in g.nodes:
    print(n)

# 🚨 6. FUNZIONI DI ANALISI NETWORKX
# NOTA: altre funzioni chiave -> len(list(g.neighbors(u))) per il grado, len(list(nx.connected_components(g))) per le componenti connesse
densita = nx.density(g)
print(f"Densita: {densita}")

# NOTA: visualizzazione grafica (solo per debug locale, non richiesta all'esame)
nx.draw(g,
        connectionstyle=["arc3,rad=0.1","arc3,rad=0.5"],
        with_labels=True,
        arrows=True)
plt.show()


# 🚨 7. MULTIGRAFO (ammette più archi paralleli tra gli stessi due nodi)
mg = nx.MultiGraph() #MultiDiGraph
mg.add_node(1)
mg.add_node(2)
mg.add_edge(1, 2, peso = 5)
mg.add_edge(1, 2, peso = 7)
