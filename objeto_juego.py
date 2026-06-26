import pygame

class ObjetoJuego:
    def __init__(self, x, y, ancho, alto, color):
        self._x = x
        self._y = y
        self.ancho = ancho
        self.alto = alto
        self.color = color

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, self.color, (self._x, self._y, self.ancho, self.alto))