import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handle_crea_grafo(self, e):
        self._model.get_luoghi()

    def handle_visita_ampiezza(self, e):
        # devo ottenere i nodi del grafo, gli chiedo al model che gli chiede al database
        for luogo in self._model._luoghi:
            print(luogo)

    def handle_visita_profondita(self, e):
        pass
