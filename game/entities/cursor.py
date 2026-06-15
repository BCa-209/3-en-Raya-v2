import pygame
import math

class Cursor:
    def __init__(self, fila, columna):
        self.fila = fila
        self.columna = columna
        self.pulso = 0.0
        self.inc_pulso = 0.05
        
    def moverArriba(self):
        if self.fila > 0:
            self.fila -= 1
            
    def moverAbajo(self, max_fil=2):
        if self.fila < max_fil:
            self.fila += 1
            
    def moverIzquierda(self):
        if self.columna > 0:
            self.columna -= 1
            
    def moverDerecha(self, max_col=2):
        if self.columna < max_col:
            self.columna += 1
            
    def getFila(self):
        return self.fila
        
    def getColumna(self):
        return self.columna
        
    def getPosicion(self):
        return (self.fila, self.columna)
        
    def update(self):
        self.pulso += self.inc_pulso
        if self.pulso > math.pi * 2:
            self.pulso -= math.pi * 2
            
    def render(self, pantalla, x, y, e, color):
        alpha_val = int(160 + 95 * math.sin(self.pulso))
        grosor = 2 if math.sin(self.pulso) > 0 else 1
        lienzo = pygame.Surface((3*e, 3*e), pygame.SRCALPHA)
        color_alpha = color + (alpha_val,)
        margen = e // 2
        pygame.draw.rect(lienzo, color_alpha, (margen, margen, 2*e, 2*e), grosor)
        
        largo = e // 3
        for (cx, cy, sx, sy) in [
            (margen, margen, 1, 1),
            (margen + 2*e, margen, -1, 1),
            (margen, margen + 2*e, 1, -1),
            (margen + 2*e, margen + 2*e, -1, -1),
        ]:
            pygame.draw.line(lienzo, color_alpha, (cx, cy), (cx + sx*largo, cy), grosor+1)
            pygame.draw.line(lienzo, color_alpha, (cx, cy), (cx, cy + sy*largo), grosor+1)
        pantalla.blit(lienzo, (x, y))