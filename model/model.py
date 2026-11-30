from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._id_map={}

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        #pulisco l'eventuale grafo costruito prima
        self.G.clear()

        #recupero tutte le filiali dal DAO e le aggiungo come nodi del grafo
        self._id_map= DAO.get_all_filiali()
        self._nodes=list(self._id_map.values())
        self.G.add_nodes_from(self._nodes)

        #recupero i collegamenti aggregati
        collegamenti = DAO.get_collegamenti_medi(self._id_map)
        for f1, f2, peso in collegamenti:
            if peso >= threshold:
                self.G.add_edge(f1, f2, weight=peso)

        self._edges=list(self.G.edges(data=True))



    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """

        return self.G.number_of_edges()


    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()


    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))

