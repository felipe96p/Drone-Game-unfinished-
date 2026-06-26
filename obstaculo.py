from objeto_juego import ObjetoJuego

class Obstaculo(ObjetoJuego):
    def __init__(self, x, y, ancho, alto):
        super().__init__(x, y, ancho, alto, (255, 0, 0))  # rojo