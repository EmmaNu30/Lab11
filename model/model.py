import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G = nx.Graph()

        stazioni_map = DAO.get_stazioni()
        if not stazioni_map:
            return

        tratte = DAO.get_tratte_fino_anno(year)
        if not tratte:
            return

        for tratta in tratte:
            id1 = tratta.id_stazione1
            id2 = tratta.id_stazione2

            if id1 in stazioni_map and id2 in stazioni_map:
                s1 = stazioni_map[id1]
                s2 = stazioni_map[id2]

                if s1 not in self.G:
                    self.G.add_node(s1)
                if s2 not in self.G:
                    self.G.add_node(s2)

                if s1 != s2:
                    self.G.add_edge(s1, s2, tratta=tratta)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        if node not in self.G:
            return 0
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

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
        if start not in self.G:
            return []

        albero_bfs = nx.bfs_tree(self.G, source=start)
        a = []
        for nodo in albero_bfs.nodes():
            if nodo != start:
                a.append(nodo)

        visitati = [start]
        da_visitare = [start]
        b = []

        while len(da_visitare) > 0:
            corrente = da_visitare.pop(0)
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati:
                    visitati.append(vicino)
                    da_visitare.append(vicino)
                    if vicino != start:
                        b.append(vicino)

        return a
