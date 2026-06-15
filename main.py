import pygame
import sys
from config import ANCHO, ALTO
from game.scenes.escena_juego import EscenaTresEnRaya

# Inicialización obligatoria de sistemas gráficos y tipografías
pygame.init()
pygame.font.init()

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Tres en Raya Pro+ ")

clock  = pygame.time.Clock()
escena = EscenaTresEnRaya(tam_tablero=3)

# Generación estática del fondo con degradado simulado
fondo = pygame.Surface((ANCHO, ALTO))
for y in range(ALTO):
    v = int(5 + 20 * (y / ALTO))
    fondo.fill((0, 0, v), pygame.Rect(0, y, ANCHO, 1))
 
# Game Loop Principal
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        escena.input(evento)
        
    escena.update()
    
    pantalla.blit(fondo, (0, 0))
    escena.render(pantalla)
    
    pygame.display.flip()
    clock.tick(60)