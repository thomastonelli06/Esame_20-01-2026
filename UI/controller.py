import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):

        try:
            n_alb = int(self._view.txtNumAlbumMin.value)
        except (ValueError, TypeError):
            self._view.show_alert("Inserisci un numero intero valido.")
            return

        if n_alb <= 0:
            self._view.show_alert("Il numero di album deve essere maggiore di zero.")
            return

        self._model.build_graph(n_alb)

        num_nodi = self._model.get_numero_nodi()
        num_archi = self._model.get_numero_archi()

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"numero nodi: {num_nodi}"))
        self._view.txt_result.controls.append(ft.Text(f"numero archi: {num_archi}"))

        for artista in self._model._artists_min_album_list:
            self._view.ddArtist.options.append(ft.DropdownOption(
                                            key=str(artista.id),
                                            text=artista.name))

        self._view.ddArtist.disabled = 0
        self._view.btnArtistsConnected.disabled = 0

    def handle_connected_artists(self, e):
        selezionato = self._view.ddArtist.value
        if selezionato is None:
            self._view.show_alert("Seleziona un artista.")
            return
        id_artista = int(selezionato)

        artista = self._model._artists_min_album_dict[id_artista]
        lista_collegati = self._model.ordina_vicini_pesati(artista)
        self._view.txt_result.controls.clear()
        for vicino,peso in lista_collegati:
            self._view.txt_result.controls.append(ft.Text(f"vicino: {vicino.id},{vicino.name} ; generi in comune: {peso} "))

        self._view.update_page()