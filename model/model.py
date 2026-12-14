import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self.load_all_artists()
        self._artists_dict = {}
        self._artists_min_album = []

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        print(f"Artisti: {self._artists_list}")

    def load_artists_with_min_albums(self, min_albums):
        for artist in self._artists_list:
            self._artists_dict[artist.id] = artist
        self._artists_min_album = DAO.get_nodi_artista(min_albums, self._artists_dict)
        return




    def build_graph(self,min_albums):
        self._graph.clear()
        self.load_artists_with_min_albums(min_albums)


        self._graph.add_nodes_from(self._artists_min_album)



