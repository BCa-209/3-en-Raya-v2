import pygame
import math
from core.entidad_base import Base

class X(Base):
    def __init__(self, x, y, e):
        super().__init__(x, y, e)
        self.escala_anim = 0.0      # Animación de aparición 0→1
        self.apareciendo = True

    def render(self, pantalla):
        e = self.e
        factor = min(self.escala_anim, 1.0)
        tam = int(3 * e * factor)
        if tam < 2:
            return

        lienzo = pygame.Surface((3*e, 3*e), pygame.SRCALPHA)
        margen = int(e * 0.25)
        
        # Sombra / borde
        color_sombra = tuple(max(0, c//4) for c in self.color)
        pygame.draw.line(lienzo, color_sombra, (margen+2, margen+2), (3*e-margen+2, 3*e-margen+2), 5)
        pygame.draw.line(lienzo, color_sombra, (3*e-margen+2, margen+2), (margen+2, 3*e-margen+2), 5)

        # Línea principal
        pygame.draw.line(lienzo, self.color, (margen, margen), (3*e-margen, 3*e-margen), 4)
        pygame.draw.line(lienzo, self.color, (3*e-margen, margen), (margen, 3*e-margen), 4)

        # Brillo central
        brillo = (
            min(255, self.color[0]+180),
            min(255, self.color[1]+180),
            min(255, self.color[2]+180),
        )
        pygame.draw.line(lienzo, brillo, (margen+4, margen+4), (3*e-margen-4, 3*e-margen-4), 1)
        pygame.draw.line(lienzo, brillo, (3*e-margen-4, margen+4), (margen+4, 3*e-margen-4), 1) 
        
        if factor < 1.0:
            lienzo = pygame.transform.scale(lienzo, (tam, tam))
 
        rot = pygame.transform.rotate(lienzo, self.alfa)
        rect = rot.get_rect(topleft=(self.x, self.y))
        pantalla.blit(rot, rect)

class O(Base):
    def __init__(self, x, y, e):
        super().__init__(x, y, e)
        self.escala_anim = 0.0
        self.apareciendo = True

    def render(self, pantalla):
        e = self.e
        factor = min(self.escala_anim, 1.0)
        tam = int(3 * e * factor)
        if tam < 2:
            return
            
        lienzo = pygame.Surface((3*e, 3*e), pygame.SRCALPHA)
        cx, cy = int(3*e/2), int(3*e/2)
        r_ext = int(3*e/2) - 2
        r_int = int(3*e/2) - int(e*0.35)
        
        # Sombra exterior
        color_sombra = tuple(max(0, c//4) for c in self.color)
        pygame.draw.circle(lienzo, color_sombra, (cx+2, cy+2), r_ext, 4)
        
        # Círculo exterior
        pygame.draw.circle(lienzo, self.color, (cx, cy), r_ext, 4)
        
        # Círculo interior
        color_int = tuple(max(0, c//2) for c in self.color)
        pygame.draw.circle(lienzo, color_int, (cx, cy), r_int, 2)
        
        # Brillo (arco)
        brillo = (
            min(255, self.color[0]+180),
            min(255, self.color[1]+180),
            min(255, self.color[2]+180),
        )
        rect_arco = pygame.Rect(cx - r_ext + 4, cy - r_ext + 4, (r_ext-4)*2, (r_ext-4)*2)
        pygame.draw.arc(lienzo, brillo, rect_arco, math.radians(120), math.radians(160), 2)
        
        if factor < 1.0:
            lienzo = pygame.transform.scale(lienzo, (tam, tam))
            
        rot = pygame.transform.rotate(lienzo, self.alfa)
        rect = rot.get_rect(topleft=(self.x, self.y))
        pantalla.blit(rot, rect)