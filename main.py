import pygame
from juego import Juego

pygame.init()

juego = Juego()

corriendo = True
clock = pygame.time.Clock()

while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    juego.actualizar()
    juego.dibujar()

    clock.tick(60)

pygame.quit()