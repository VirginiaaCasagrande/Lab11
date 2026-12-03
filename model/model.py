import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._lista_tratte = []  #Lista che conterrà gli oggetti Tratta recuperati dal databse
        self._lista_stazioni = []  #Lista che conterrà tutti gli oggetti Stazione recuperati dal database

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """


        self.G.clear()  #Svuoto il grafico per eliminare eventuali nodi e archi di precedenti chiamate

        #Recupero dal database, tramite DAO, tutte le tratte fino all'anno indicato come parametro
        self._lista_tratte = DAO.get_tratte(year)  #Restituisce una lista di oggetti Tratta

        #Scorro tutte le tratte e aggiungo un arco tra le due stazioni collegate.
        #I nodi corrispondenti vengono creati automaticamente (se non sono già presenti) nel momento in cui aggiungo un arco tra le due tratte
        for tratta in self._lista_tratte:
            self.G.add_edge(tratta.id_stazione1, tratta.id_stazione2)



    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """

        #Controllo se la lista delle stazioni è già stata caricata
        if len(self._lista_stazioni) !=0:
            pass
        else:
            #Recupero dal database tramite DAO tutte le stazioni se non è già stato fatto
            self._lista_stazioni = DAO.get_stazioni()

        result = []  #Lista che conterrà solo le stazioni che sono presenti nel grafo

        #Per ogni stazione recuperata dal database, se l'id della stazione è
        #presente nel grafo, ossia se è un nodo, aggiungo l'oggetto Stazione al risultato.
        #Il grafo contiene come nodi gli ID delle stazioni non direttamente gli oggetti Stazione
        for stazione in self._lista_stazioni:
            if stazione.id in self.G:   #Se l'ID della stazione è presente nel grafo, aggiungo alla lista
                                        #l'oggetto Stazione corrispondente
                result.append(stazione)

        return result


    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """

        numero_vicini = 0

        for vicino in self.G.neighbors(node.id):
            numero_vicini +=1

        return numero_vicini



    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """

        visitati = set()   #Insieme che conterrà tutti i nodi già visitati
        componenti_connesse = 0   #Contatore delle componenti connesse

        #Scorro tutti i nodi del grafo
        for nodo in self.G:
            if nodo not in visitati:  #Se il nodo non è stato ancora visitato, allora ho trovato una nuova componente connessa
                componenti_connesse +=1

                #Funzione ricorsiva che visita tutti i nodi raggiungibili da quello corrente
                def ricorsione(nodo_corrente):
                    #Segno il nodo corrente come visitato
                    visitati.add(nodo_corrente)
                    #Considero tutti i vicini del nodo corrente e se il vicino non è ancora stato visitato,
                    #continuo la visita in maniera ricorsiva
                    for vicino in self.G.neighbors(nodo_corrente):
                        if vicino not in visitati:
                            ricorsione(vicino)

                #Avvio la visita in profondità partendo dal nodo individuato nel ciclo esterno
                ricorsione(nodo)

        return componenti_connesse



    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        #start è un oggetto stazione mentre il grafo contiene gli ID delle stazioni, quindi devo estrarre l'ID per poter
        #utilizzarlo con NetworkX
        start = start.id
        a = self.get_reachable_recursive(start)
        b = self.get_reachable_bfs_tree(start)

        return b


    def get_reachable_recursive(self, start):
            visitati = set()   #Conterrà gli ID dei nodi già visitati
            stazioni_raggiungibili = []  #Conterrà le stazioni raggiungibili

            def ricorsione(nodo_corrente):
                visitati.add(nodo_corrente)

                #Recupero i vicini del nodo corrente e, se non sono già stati
                #visitati, li segno come visitati
                for vicino in self.G.neighbors(nodo_corrente):
                    if vicino not in visitati:
                        visitati.add(vicino)

                        #Recupero dalla lista delle stazioni la stazione con lo stesso ID del vicino
                        for stazione in self._lista_stazioni:
                            if stazione.id == vicino:
                                #Salvo il nome e l'ID nella lista dei risultati
                                stazioni_raggiungibili.append((stazione.nome, stazione.localita))
                        #Richiamo la funzione sul vicino così continuo a esplorare il grafo partendo da un nuovo nodo
                        ricorsione(vicino)

            #Avvio la ricorsione partendo dalla stazione iniziale
            ricorsione(start)

            risultato = []  #Conterrà le stringhe dei risultati già formattate
            for nome, localita in stazioni_raggiungibili:
                risultato.append(f'{nome} ({localita})')

            return risultato


    def get_reachable_bfs_tree(self, start):


        albero = nx.bfs_tree(self.G, start)
        stazioni_raggiungibili = []  #Conterrà le informazioni relative alle stazioni raggiungibili

        #Scorro tutti i nodi presenti nell'albero BFS
        for vicino in albero.nodes():
            if vicino != start:  #escludo il nodo di partenza che non deve essere compreso nel risultato
                #cerco nella lista delle stazioni l'oggetto con lo stesso ID del vicino e quando lo trovo
                #salvo le informazioni necessarie nella lista dei risultati
                for stazione in self._lista_stazioni:
                    if stazione.id == vicino:
                        stazioni_raggiungibili.append((stazione.nome, stazione.localita))

        risultato = []  #lista che conterrà i risultati formattati
        for nome, localita in stazioni_raggiungibili:
            risultato.append(f'{nome} ({localita})')
        return risultato






