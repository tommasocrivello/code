import networkx as nx
import matplotlib.pyplot as plt

# ==============================================================================
# [TEORIA] GRAFO ORIENTATO (DiGraph)
# Per la prima volta usiamo un grafo diretto: l'arco (u, v) != (v, u).
# ==============================================================================
G = nx.DiGraph() #Directed ovvero orientato

# Costruisco un grafo con elementi di tipo (u v weight)
# [NOTA PROF] Non serve chiamare add_node(): NetworkX crea i nodi in automatico dagli archi.
lista_archi = [(0, 1, 2), (0, 4, 4), (3, 0, 8),
               (1, 2, 3), (2, 4, 4), (2, 3, 5),
               (4, 3, 7)]

# >>> [REGOLA D'ORO ESAME] <<<
# add_weighted_edges_from() assegna di default la chiave "weight" al peso.
# Il prof consiglia di chiamare SEMPRE l'attributo "weight" (e non "peso"),
# perché tutti gli algoritmi di NetworkX lo cercano automaticamente con quel nome.
G.add_weighted_edges_from(lista_archi)

# ==============================================================================
# [TEORIA / ESAME] FLOYD-WARSHALL (All-Pairs Shortest Path - APSP)
# - Calcola i cammini minimi tra TUTTE le coppie di nodi (u, v).
# - Complessità: O(V^3) (3 cicli annidati) -> troppo lento su grafi grandi (es. 20.000 nodi).
# - [ATTENZIONE] Restituisce SOLO le distanze (matrice/dizionario di dizionari).
#   Per avere anche i percorsi serve: nx.floyd_warshall_predecessor_and_distance(G)
# - [ESAME] NON va mai implementato a mano. All'esame lavoriamo quasi sempre
#   su singola sorgente (Dijkstra o ricorsione custom).
# ==============================================================================
fw = nx.floyd_warshall(G)

# Stampa riga per riga la tabella delle distanze: {destinazione: costo_minimo}
for a, b in fw.items():
    print(a)
    print(dict(b))


# ==============================================================================
# [OPZIONALE / SOLO DEBUG] VISUALIZZAZIONE CON MATPLOTLIB
# Non richiesta all'esame (le immagini di esempio sono già fornite nel testo).
# ==============================================================================
# [ATTENZIONE] Fissa le coordinate dei nodi: senza layout ogni run li sposta a caso.
pos = nx.planar_layout(G)

# Disegna nodi e archi con le etichette dei nodi (with_labels=True)
nx.draw(G, pos, with_labels=True)

# Estrae {(u, v): peso} e lo stampa sugli archi.
# [TRAPPOLA IN AULA] Usare draw_networkx_edge_labels (NON draw_networkx_labels!).
labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

plt.show()
#plt.savefig("floyd.png")  # Salva il grafo come PNG nella cartella del progetto
