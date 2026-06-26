from objeto_juego import ObjetoJuego

class Dron(ObjetoJuego):
    def __init__(self, x, y):
        super().__init__(x, y, 50, 50, (0, 255, 0))

    def mover(self, dx, dy):
        self._x += dx
        self._y += dy