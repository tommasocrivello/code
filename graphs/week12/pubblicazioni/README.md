# Esercizio «Pubblicazioni scientifiche» (cammini)

Esercizio di programmazione Python · MySQL · DAO · Flet · NetworkX

Il database fornito raccoglie informazioni su pubblicazioni scientifiche e autori. Una pubblicazione può avere più autori; uno stesso autore può aver collaborato a più pubblicazioni con lo stesso coautore o con lo stesso gruppo di coautori. 
Nell'esercizio si rappresentano le collaborazioni fra autori mediante un grafo, individuando gli autori collegati, anche indirettamente, a un autore selezionato.

## Struttura dei dati

| Tabella | Informazioni principali                                                                                |
| --- |--------------------------------------------------------------------------------------------------------|
| `authors` | Identificativo e nome degli autori.                                                                    |
| `publications` | Identificativo, titolo e anno delle pubblicazioni; sede editoriale.                                    |
| `authorship` | Associazione fra una pubblicazione e uno dei suoi autori.                                              |
| `venues` | Sedi editoriali in cui compaiono le pubblicazioni (conferenze e riviste).                              |
| `topics` | Argomenti di ricerca.                                                                                  |
| `publication_topics` | Associazione fra pubblicazioni e argomenti: ciascuna pubblicazione può avere più argomenti.            |
| `institutions` | Istituzioni di affiliazione degli autori.                                                              |
| `authorship_institutions` | Associazione fra un autore per una pubblicazione e le istituzioni dichiarate per quella pubblicazione. |

Lo parte dello schema del database rilevante per questo esercizio è mostrata nella figura seguente:

<img src="database/schema_db.png" alt="Schema del database" width="600">


## 1. Costruzione del grafo

Alla pressione del pulsante «Crea grafo», costruire un grafo **semplice, non orientato e pesato** nel quale i nodi rappresentano tutti gli autori presenti in `authors`, inclusi quelli privi di collaborazioni. Due autori sono collegati se risultano coautori di almeno una pubblicazione. Il peso di un arco rappresenta il **numero di pubblicazioni cui hanno collaborato entrambi gli autori**. Una coppia di autori corrisponde a un solo arco, anche quando ha più pubblicazioni in comune. Mostrare nell'interfaccia il numero di nodi e il numero di archi, insieme alle 20 collaborazioni di peso maggiore. 

## 2. Componente connessa

Permettere all'utente di inserire in una casella di testo l'identificativo di un autore (`author_id`). Verificare che il valore sia un numero intero e che identifichi un autore presente nel grafo.

Alla pressione del pulsante «Componente connessa», determinare la componente connessa che contiene l'autore selezionato e mostrare il numero di autori che ne fanno parte. Un autore privo di collaborazioni costituisce una componente connessa di un solo nodo.

A titolo di esempio, per l'autore **4070** la dimensione della componente connessa è 1250, per **19941** è 2, per **19881** è 3, per **19781** è 5, per **19581** è 10 e per **19181** è 20.

## 3. Cammino di collaborazione di peso massimo

Modificare l'interfaccia per consentire la ricerca del cammino di collaborazione di peso massimo. Dopo la selezione dell'autore al punto precedente, abilitare un menu per scegliere **LUN**, il numero di autori nel cammino. Il menu deve contenere i valori interi da 2 fino al minore tra 5 e la dimensione della componente connessa dell'autore selezionato. Se la componente contiene un solo autore, la ricerca non può essere avviata.

Alla pressione del pulsante **«Cerca cammino»**, individuare, tra i cammini che partono dall'autore selezionato e comprendono esattamente **LUN autori distinti**, quello di **peso totale massimo**. L'autore finale può essere qualsiasi autore raggiungibile. Tutti gli autori del cammino devono aver indicato, in almeno una propria pubblicazione, un'istituzione situata **nello stesso Paese**. Le istituzioni possono essere diverse; il Paese comune non viene scelto dall'utente.

Il peso totale del cammino è la **somma dei pesi degli archi percorsi**. I pesi degli archi restano quelli definiti al punto 1: per ogni coppia di autori contano tutte le pubblicazioni firmate insieme, indipendentemente dal Paese delle istituzioni indicate in tali pubblicazioni. LUN indica il numero di **autori**, non il numero di archi.

Implementare la ricerca nel **model** mediante una **funzione ricorsiva** che esplori i vicini dell'ultimo autore del cammino parziale, senza visitare due volte lo stesso autore. Durante l'esplorazione verificare che esista ancora almeno un Paese comune a tutti gli autori del cammino parziale. 

Mostrare nell'interfaccia gli autori del cammino trovato **nell'ordine di percorrenza** e il **peso totale**. Se non esiste un cammino che soddisfi tutti i vincoli, mostrare un messaggio appropriato. La dimensione della componente connessa, da sola, non garantisce che esista un cammino valido per ogni valore di LUN proposto dal menu.

Per l'autore **4070** un cammino di lunghezza 4 attraversa gli autori Naomi O'Connor (4070), Anna Fischer (3710), Amara Muller (3241) e Liam Martin (3770), con **peso totale 5** (pesi degli archi 1, 2 e 2). Nel caso specifico, gli autori hanno un'affiliazione Portogallo. A parità di peso potrebbe essere mostrato un cammino diverso. Si suggerisce iniziare a verificare il funzionamento con valori di LUN bassi. 

## Gestione degli errori

Gestire gli errori di inserimento e validazione, gli eventuali problemi di accesso al database e il caso in cui l'utente richieda la componente connessa prima che il grafo sia stato costruito. Mostrare messaggi comprensibili nell'interfaccia, senza lasciare eccezioni non gestite.
