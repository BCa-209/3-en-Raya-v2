import pygame
from core.entidad_base import Base
from config import NEON_AMAR

class Tablero(Base):
    def __init__(self, x, y, e, tam=3):
        super().__init__(x, y, e)
        self.tam = tam

    def render(self, pantalla):
        e = self.e
        n = self.tam
        total = n * 3 * e
        lienzo = pygame.Surface((total + 4, total + 4), pygame.SRCALPHA)
        
        fondo = pygame.Surface((total, total), pygame.SRCALPHA)
        fondo.fill((10, 10, 40, 180))
        lienzo.blit(fondo, (2, 2))
        
        # Líneas interiores
        for i in range(1, n):
            pygame.draw.line(lienzo, self.color, (i * 3 * e + 2, 2), (i * 3 * e + 2, total + 2), 2)
            pygame.draw.line(lienzo, self.color, (2, i * 3 * e + 2), (total + 2, i * 3 * e + 2), 2)
            
        # Brillo suave en líneas
        brillo = (
            min(255, self.color[0]+100),
            min(255, self.color[1]+100),
            min(255, self.color[2]+100),
        )
        for i in range(1, n):
            pygame.draw.line(lienzo, brillo, (i * 3 * e + 2, 2), (i * 3 * e + 2, total + 2), 1)
            pygame.draw.line(lienzo, brillo, (2, i * 3 * e + 2), (total + 2, i * 3 * e + 2), 1)
            
        # Marco exterior
        pygame.draw.rect(lienzo, self.color, (0, 0, total + 4, total + 4), 2)
        
        # Esquinas decorativas
        largo_esq = int(e * 0.8)
        grosor_esq = 3
        for (ox, oy, dx, dy) in [
            (0, 0, 1, 1), (total+3, 0, -1, 1),
            (0, total+3, 1, -1), (total+3, total+3, -1, -1)
        ]:
            pygame.draw.line(lienzo, NEON_AMAR, (ox, oy), (ox + dx*largo_esq, oy), grosor_esq)
            pygame.draw.line(lienzo, NEON_AMAR, (ox, oy), (ox, oy + dy*largo_esq), grosor_esq)
            
        rot = pygame.transform.rotate(lienzo, self.alfa)
        rect = rot.get_rect(topleft=(self.x, self.y))
        pantalla.blit(rot, rect)