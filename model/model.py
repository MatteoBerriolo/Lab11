from collections import deque

import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        # Grafo non orientato e non pesato (richiesto dalla traccia)
        self.G = nx.Graph()

    # ESERCIZIO 1

    def build_graph(self, year: int):
        """
        Costruisce il grafo delle stazioni con le tratte fino all'anno indicato.
        I nodi sono solo le stazioni con almeno una tratta: add_edge() crea
        automaticamente i nodi mancanti, quindi non li aggiungiamo a mano.
        """
        # Svuota il grafo: senza questo, premere il bottone due volte con anni
        # diversi accumulerebbe gli archi dei calcoli precedenti
        self.G.clear()

        # Dizionario id -> oggetto Stazione. Serve perché le tratte contengono
        # solo gli id, ma i nodi del grafo devono essere oggetti Stazione
        mappa = {s.id: s for s in DAO.get_stazioni()}

        # Ogni tratta diventa un arco tra le due stazioni corrispondenti
        for id1, id2 in DAO.get_tratte(year):
            self.G.add_edge(mappa[id1], mappa[id2])

    def get_nodes(self):
        """
        :return: lista delle stazioni (nodi) presenti nel grafo
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Grado del nodo = numero di stazioni collegate direttamente.
        :param node: oggetto Stazione
        :return: numero di vicini diretti
        """
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Una componente connessa è un gruppo di stazioni raggiungibili tra loro.
        :return: numero di componenti connesse del grafo
        """
        return nx.number_connected_components(self.G)

    # ESERCIZIO 2

    def get_reachable(self, start):
        """
        Calcola le stazioni raggiungibili da `start` con tre tecniche diverse
        (la traccia ne richiede almeno due) e le confronta.
        :param start: stazione di partenza (non compare nel risultato)
        :return: lista delle stazioni raggiungibili
        """
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        # Controllo di coerenza: i tre metodi devono dare gli stessi nodi.
        # Si confrontano come insiemi perché l'ordine può essere diverso.
        print("Metodi concordi:", set(a) == set(b) == set(c))

        return a

    def get_reachable_bfs_tree(self, start):
        """
        Tecnica 1: metodo NetworkX. bfs_tree costruisce l'albero di visita in
        ampiezza; i suoi nodi sono tutti quelli raggiungibili, compreso start.
        """
        albero = nx.bfs_tree(self.G, start)
        nodi = list(albero.nodes())
        nodi.remove(start)  # start non va incluso nell'elenco
        return nodi

    def get_reachable_iterative(self, start):
        """
        Tecnica 2: algoritmo iterativo (visita in ampiezza a mano).
        - visitati: stazioni già incontrate, per non rivisitarle
        - da_visitare: coda delle stazioni di cui devo ancora guardare i vicini
        """
        visitati = {start}
        da_visitare = deque([start])

        while da_visitare:                      # finché ci sono nodi da esplorare
            corrente = da_visitare.popleft()    # estrae il nodo in testa alla coda
            for vicino in self.G.neighbors(corrente):
                if vicino not in visitati:      # solo i vicini mai visti
                    visitati.add(vicino)
                    da_visitare.append(vicino)

        visitati.remove(start)
        return list(visitati)

    def get_reachable_recursive(self, start):
        """
        Tecnica 3: DFS ricorsiva. La funzione di supporto _dfs riempie l'insieme
        `visitati` richiamandosi su ogni vicino non ancora visitato.
        """
        visitati = set()
        self._dfs(start, visitati)
        visitati.remove(start)
        return list(visitati)

    def _dfs(self, nodo, visitati):
        """
        Funzione di supporto della DFS ricorsiva.
        Caso base implicito: quando tutti i vicini sono già visitati, il ciclo
        non fa nulla e la ricorsione si ferma.
        """
        visitati.add(nodo)
        for vicino in self.G.neighbors(nodo):
            if vicino not in visitati:
                self._dfs(vicino, visitati)