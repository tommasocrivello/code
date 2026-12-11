# Esercizio «Sentieri del parco (cammini minimi)»

Python · DAO/MySQL · Flet · NetworkX

Un ente mantiene la rete dei sentieri di un parco naturale. Ogni luogo
(ingresso, bivio, rifugio, belvedere, ecc.) è un nodo del grafo. Due luoghi sono
collegati se esiste almeno un sentiero fra loro. I percorsi sono percorribili in
entrambi i versi. La GUI Flet è stata predisposta con controlli per 
la costruzione del grafo e per effettuare visite sullo stesso.

## Base di dati

Lo schema del database è mostrato nella figura seguente:

<img src="database/schema_db.png" alt="Schema del database" width="400">

Il DAO contiene solo `read_all_luoghi()` e `read_all_sentieri()`, utilizzate nel **model** per la costruzione 
del grafo mediante lettura dei luoghi e sucessiva lettura dei sentieri in un colpo solo. 

La rete comprende 600 luoghi: 32 località e 568 segnavia numerati. Le quattro
componenti permettono di osservare visite con risultati differenti. 
Per 12 coppie di luoghi il database contiene due sentieri alternativi,
con lunghezze e difficoltà proprie.  

## 1. Costruzione del grafo

Il **model** è stato predisposto per costruire un multigrafo pesato, nel quale se più sentieri collegano due luoghi, si
  aggiunge un arco per ciascun sentiero. Per ogni sentiero, il peso è la lunghezza in chilometri moltiplicata per un fattore di difficoltà pari a `1` per `T` e
  `1,5` per `E`.

## 2. Visita del grafo

Consentire la scelta del luogo di partenza e realizzare una visita in
profondità (DFS) ed una visita in ampiezza (BFS) del grafo. Mostrare i luoghi raggiungibili nell'ordine di ciascuna visita, compresa la
partenza. 

## 3. Cammini di costo minimo

Partendo dal multigrafo pesato, calcolare il percorso meno impegnativo tra due
luoghi del parco. Per questo calcolo, si utilizzi un grafo semplice, non orientato e pesato. 
Se due luoghi sono collegati da più sentieri, rappresentarli con
un solo arco, attribuendogli il costo del sentiero meno impegnativo.

Consentire all’utente di scegliere il luogo di partenza e quello di arrivo aggiungendo nella **view** i menu **«Luogo di partenza»** e **«Luogo di arrivo»** e gestendo i relativi eventi nel **controller**. 

Calcolare il cammino di costo minimo (ad esempio utilizzando l'implementazione dell’algoritmo di Dijkstra 
messa a disposizione da NetworkX oppure scrivendo una funzione ricorsiva) e visualizzare
la sequenza dei luoghi attraversati e il costo complessivo. Gestire anche il
caso in cui non esista un percorso tra i due luoghi.

