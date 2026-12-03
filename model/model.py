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
        #Riceve come parametro un oggetto Stazione, mentre nel grafo sono memorizzati gli ID delle stazioni.
        #node.id recupera l'ID della stazione
        return self.G.degree(node.id)

        # TODO

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """

        #Uso il metodo di NetworkX per contare quante componenti connesse ci sono nel grafo
        return nx.number_connected_components(self.G)

        # TODO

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

        # TODO
