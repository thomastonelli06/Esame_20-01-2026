import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        self._model.build_graph()
        try:
            n_alb = int(self._view.txtNumAlbumMin.value)
        except (ValueError, TypeError):
            self._view.show_alert("Inserisci un numero intero valido.")
            return

        if n_alb <= 0:
            self._view.show_alert("Il numero di album deve essere maggiore di zero.")
            return

        self._model.build_graph(n_alb)

    def handle_connected_artists(self, e):
        pass


