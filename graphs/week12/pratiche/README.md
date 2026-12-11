# Pratiche amministrative

Esercizio di programmazione Python · MySQL · DAO · Flet · NetworkX

Un'amministrazione gestisce le pratiche attraverso una sequenza di fasi. 
Il passaggio da una fase all'altra è affidato a un ufficio e richiede un tempo previsto. 
Una pratica può seguire percorsi diversi: lo scopo dell'esercizio è rappresentare i possibili passaggi 
mediante un grafo e individuare, tra una fase di partenza e una di destinazione, l'**iter di durata massima** che 
non superi un numero assegnato di passaggi.

## Struttura dei dati

| Tabella | Informazioni principali |
| --- | --- |
| `fasi` | Identificativo, nome e descrizione di ciascuna fase del processo. |
| `uffici` | Identificativo e nome degli uffici coinvolti. |
| `transizioni` | Fase di origine, fase di destinazione, ufficio responsabile e tempo previsto, in ore. |
| `tipi_pratica` | Tipologie di pratica; disponibili per esercizi futuri. |
| `pratiche` | Pratiche aperte, con tipologia e fase corrente; disponibili per esercizi futuri. |

Ogni record di `transizioni` descrive un **possibile passaggio** da una fase a un'altra, gestito da un ufficio. 
Possono esistere più transizioni dalla stessa fase di origine alla stessa fase di destinazione, con uffici e tempi 
diversi. Il tempo previsto è un numero positivo. 

Le tabelle `tipi_pratica` e `pratiche` fanno parte del database, ma non sono necessarie per lo svolgimeto di questo esercizio.  Lo parte dello schema del database rilevante per questo esercizio è mostrata nella figura seguente:

<img src="database/schema_db.png" alt="Schema del database" width="600">


## 1. Costruzione e analisi del grafo

Permettere all'utente di inserire un numero intero positivo **x**, che rappresenta il numero minimo di uffici coinvolti in una fase. Alla pressione del pulsante **«Analizza processo»**, costruire un grafo **semplice, orientato e pesato** con le seguenti caratteristiche:

- I nodi rappresentano le fasi coinvolte, come origine o destinazione di una transizione, in passaggi gestiti da **almeno x uffici distinti**. Per ciascuna fase contare gli uffici delle transizioni in ingresso e in uscita, senza contare due volte lo stesso ufficio.
- Esiste un arco dalla fase **A** alla fase **B** se il database contiene almeno una transizione da A a B e **entrambe le fasi sono presenti nel grafo**. Una transizione da B ad A, se presente, dà luogo a un arco distinto e di verso opposto.
- Il peso dell'arco A → B è il **tempo previsto più alto** fra le transizioni da A a B. Quando esistono più alternative, questo peso rappresenta il passaggio più lento fra le due fasi.

Mostrare nell'interfaccia il **numero di nodi** e il **numero di archi**. Ad esempio, per un valore di x pari a **2** il numero di nodi è 30, il numero di archi 92. Per x pari a **5** il numero di nodi è 23, il numero di archi 63.

Permettere poi di selezionare da un menu una fase del grafo, indicata con **f₁**. Alla pressione del pulsante **«Fasi successive»**, mostrare le fasi raggiungibili direttamente da f₁ seguendo gli archi uscenti, in **ordine decrescente di peso**, indicando il tempo previsto per ogni passaggio.

Ad esempio, per x pari a **5**, selezionando la fase **12 - Analisi normativa** le fase successive sono 19 - Validazione istruttoria (25 ore), 16 - Riesame istruttorio (24 ore), 17 - Parere specialistico (22 ore) e 23 - Controllo provvedimento (18 ore)

## 2. Iter di una pratica

Permettere all'utente di selezionare da un menu una fase di destinazione **f₂**, diversa da f₁, e un numero intero positivo **t**: il numero **massimo** di passaggi che la pratica può compiere.

Alla pressione del pulsante **«Cerca percorso»**, cercare un **possibile iter di lavorazione della pratica da f₁ a f₂**. L'iter è una sequenza di fasi attraversate dalla pratica seguendo il verso delle transizioni presenti nel grafo. 
Tra i percorsi che comprendono **al massimo t archi**, individuare quello di **durata totale massima**. 
La durata totale è la **somma dei pesi degli archi attraversati**: per ogni coppia di fasi consecutive si considera dunque il tempo più alto previsto per un passaggio tra quelle fasi. 
Il percorso può comprendere meno di t passaggi e **non può attraversare due volte la stessa fase**.

Mostrare le fasi dell'iter trovato **nell'ordine di percorrenza**, il **numero di passaggi** e la **durata totale in ore**. 
Se non esiste un iter valido da f₁ a f₂, mostrare un messaggio appropriato.

Ad esempio, con x pari a **5**, selezionando come fase di partenza **12 - Analisi normativa**, come fase di destinazione **25 - Approvazione** e per t un valore pari a **4**, l'iter di durata massima ha lunghezza pari a 4 ed attraversa le fasi 16 - Riesame istruttorio (24 ore), 10 - Valutazione tecnica (23 ore), 18 - Parere legale (27) e, appunto, 25 - Approvazione (28 ore) per una durata totale di 102 ore. 

Con destinazione **23 - Controllo provvedimento** e t pari a **3**, invece, il percorso di durata massima ha lunghezza pari a 2 ed attraversa le fasi 16 - Riesame istruttorio (24 ore) e 23 - Controllo provvedimento (27 ore) per una durata totale di 51 ore; non esiste un iter tra quelle due fasi di lunghezza esattamente pari a 3. 

**Nota.** L'iter individuato rappresenta il percorso potenzialmente più lento tra quelli ammessi dai dati e dai vincoli dell'esercizio. 
Si suggerisce di provare inizialmente valori bassi di t, perché il numero di iter da esaminare può crescere rapidamente.

## Gestione degli errori

Gestire gli errori di inserimento e validazione, gli eventuali problemi di accesso al database, le selezioni mancanti e le richieste effettuate prima della costruzione del grafo. Se l'utente modifica x e ricostruisce il grafo, aggiornare i menu delle fasi in base ai nuovi nodi. Mostrare messaggi comprensibili nell'interfaccia, senza lasciare eccezioni non gestite.
