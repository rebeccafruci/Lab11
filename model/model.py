import networkx as nx
from database.dao import DAO
from collections import deque


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._id_map={}


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()
        self._id_map=DAO.get_all_stazioni()
        if not self._id_map:
            return

        tratte=DAO.get_tratte_fino_ad_anno(year)
        if not tratte:
            return

        for id_s1,id_s2 in tratte:
            s1=self._id_map.get(id_s1)
            s2=self._id_map.get(id_s2)
            if s1 is not None and s2 is not None and s1!=s2:
                self.G.add_edge(s1,s2)


    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        if node in self.G:
            return self.G.degree(node)
        return 0

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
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

        if start not in self.G:
            return []

        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        return a

    def get_reachable_bfs_tree(self, start):
        """Tecnica 1: Metodo NetworkX bfs_tree()."""
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes())
        nodes.remove(start)
        return nodes

    def get_reachable_iterative(self, start):
        """Tecnica 2: Visita iterativa con lista visitati e coda da_visitare."""
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            corrente = da_visitare.popleft()
            if corrente not in visitati:
                visitati.append(corrente)
                for vicino in self.G.neighbors(corrente):
                    if vicino not in visitati and vicino not in da_visitare:
                        da_visitare.append(vicino)

        visitati.remove(start)
        return visitati

    def get_reachable_recursive(self, start):
        """Tecnica 3: Visita ricorsiva DFS."""
        visitati = []
        self._dfs_ricorsiva(start, visitati)
        visitati.remove(start)
        return visitati

    def _dfs_ricorsiva(self, nodo, visitati):
        visitati.append(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self._dfs_ricorsiva(vicino, visitati)
