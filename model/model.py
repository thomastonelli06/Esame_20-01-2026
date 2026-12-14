from operator import itemgetter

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
        self._artisti_dmin = []

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()
        print(f"Artisti: {self._artists_list}")

    def load_artists_with_min_albums(self, min_albums):
        self._artists_min_album_list.clear()
        self._artists_min_album_dict.clear()
        for artist in self._artists_list:
            self._artists_dict[artist.id] = artist
        self._artists_min_album_list = DAO.get_nodi_artista(min_albums, self._artists_dict)
        for a in self._artists_min_album_list:
            self._artists_min_album_dict[a.id] = a
        return

    def load_archi(self):

        return DAO.get_archi(self._artists_dict)


    def build_graph(self,min_albums):

        self._graph.clear()
        self.load_artists_with_min_albums(min_albums)
        self._graph.add_nodes_from(self._artists_min_album_list)
        lista_tuple = self.load_archi()
        for art1, art2, peso in lista_tuple:
            if art1 in self._artists_min_album_list and art2 in self._artists_min_album_list:
                self._graph.add_edge(art1, art2, weight=peso)



        print(f"Nodi: {self._graph.number_of_nodes()}")

    def get_numero_nodi(self):
        return self._graph.number_of_nodes()

    def get_numero_archi(self):
        return self._graph.number_of_edges()

    def ordina_vicini_pesati(self,artista):
        vicini = self._graph.neighbors(artista)
        collegati = []
        for vicino in vicini:
            peso = (self._graph[artista][vicino]["weight"])
            collegati.append((vicino, peso))

        collegati.sort(key=itemgetter(1))

        return collegati

    def get_artista(self,id_artista):
        return self._artists_dict[id_artista]

    def get_artista_dmin(self,dmin):
        self._artisti_dmin.clear()
        self._artisti_dmin =  DAO.get_artist_dmin(dmin,self._artists_min_album_dict)

    def cerca_cammino(self, selezionato, d_min, n_art):
        #recuopero artisti di partenza e gli ammessi.
        self.get_artista_dmin(d_min)
        artista_selezionato = self._artists_dict[selezionato]
        artisti_ammessi_lista = self._artisti_dmin

        self._cammino_migliore = []
        self._peso_migliore = -5


        self.ricorsione(artista_selezionato,artisti_ammessi_lista,n_art, [artista_selezionato], 0)

        return self._cammino_migliore, self._peso_migliore

    def ricorsione(self,artista_attuale, artisti_disponibili, n_art, lista_parziale : list, pesotot : int):

        if len(lista_parziale) == n_art:
            if pesotot > self._peso_migliore:
                self._peso_migliore = pesotot
                self._cammino_migliore = lista_parziale.copy()

                return

        else:
            vicini = self._graph.neighbors(artista_attuale)

            for vicino in vicini:
                if vicino in artisti_disponibili and vicino not  in lista_parziale:
                    lista_parziale.append(vicino)
                    peso = int(self._graph[artista_attuale][vicino]["weight"])
                    pesotot += peso
                    artisti_disponibili.pop(vicino)
                    self.ricorsione(vicino,artisti_disponibili, n_art, lista_parziale, pesotot)

                    lista_parziale.pop()