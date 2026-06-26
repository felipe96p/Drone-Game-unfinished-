import random
from obstaculo import Obstaculo

class Escenario:
    def __init__(self, ancho_pantalla, alto_pantalla):
        self._ancho = ancho_pantalla
        self._alto = alto_pantalla
        self._obstaculos = []

        self._generar_obstaculos()

    def _generar_obstaculos(self):
        for _ in range(5):  # cantidad de obstáculos
            x = random.randint(0, self._ancho - 50)
            y = random.randint(0, self._alto - 50)

            obstaculo = Obstaculo(x, y, 50, 50)
            self._obstaculos.append(obstaculo)

    def dibujar(self, pantalla):
        for obstaculo in self._obstaculos:
            obstaculo.dibujar(pantalla)

    def mantener_en_limites(self, dron):
        # LÍMITES EN X
        if dron.x < 0:
            dron._x = 0

        if dron.x + dron.ancho > self._ancho:
            dron._x = self._ancho - dron.ancho

        # LÍMITES EN Y
        if dron.y < 0:
            dron._y = 0

        if dron.y + dron.alto > self._alto:
            dron._y = self._alto - dron.alto

    def verificar_colision(self, dron):
        for obstaculo in self._obstaculos:
            if (
                dron.x < obstaculo.x + obstaculo.ancho and
                dron.x + dron.ancho > obstaculo.x and
                dron.y < obstaculo.y + obstaculo.alto and
                dron.y + dron.alto > obstaculo.y
            ):
                return True

        return False