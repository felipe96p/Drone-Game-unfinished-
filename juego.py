import pygame
from dron import Dron
from escenario import Escenario

class Juego:
    def __init__(self):
        self._ancho = 800
        self._alto = 600

        self._pantalla = pygame.display.set_mode((self._ancho, self._alto))
        pygame.display.set_caption("Juego del Dron")

        self._dron = Dron(100, 100)
        self._escenario = Escenario(self._ancho, self._alto)

    def actualizar(self):
        teclas = pygame.key.get_pressed()

        dx, dy = 0, 0

        if teclas[pygame.K_LEFT]:
            dx = -5
        if teclas[pygame.K_RIGHT]:
            dx = 5
        if teclas[pygame.K_UP]:
            dy = -5
        if teclas[pygame.K_DOWN]:
            dy = 5

        self._dron.mover(dx, dy)

        # límites
        self._escenario.mantener_en_limites(self._dron)

    def dibujar(self):
        self._pantalla.fill((0, 0, 0))

        self._escenario.dibujar(self._pantalla)
        self._dron.dibujar(self._pantalla)

        pygame.display.flip()