import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self.load_all_artists()
        self._artists_dict = {}
        self._artists_min_album_list = []
        self._artists_min_album_dict = {}

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        print(f"Artisti: {self._artists_list}")

    def load_artists_with_min_albums(self, min_albums):
        for artist in self._artists_list:
            self._artists_dict[artist.id] = artist
        self._artists_min_album_list = DAO.get_nodi_artista(min_albums, self._artists_dict)
        for a in self._artists_min_album_list:
            self._artists_min_album_dict[a.id] = a
        return

    def load_archi(self):
        DAO.get_archi()


    def build_graph(self,min_albums):
        self._graph.clear()
        self.load_artists_with_min_albums(min_albums)


        self._graph.add_nodes_from(self._artists_min_album_list)
        print(f"Nodi: {self._graph.number_of_nodes()}")


