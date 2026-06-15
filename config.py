import pygame
import numpy as np

# Inicialización de audio previa
pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()

# Dimensiones de la pantalla
ANCHO = 600
ALTO  = 450

# Paleta de Colores
NEGRO      = (  0,   0,   0)
BLANCO     = (255, 255, 255)
NEON_ROSA  = (255,  20, 147)
NEON_CYAN  = (  0, 255, 255)
NEON_VERDE = (  0, 255, 128)
NEON_AMAR  = (255, 255,   0)
NEON_NARAN = (255, 140,   0)
GRIS_OSC   = ( 30,  30,  30)
GRIS_MED   = ( 60,  60,  60)
AZUL_OSC   = (  5,   5,  25)

TECLA_ARRIBA    = pygame.K_UP
TECLA_ABAJO     = pygame.K_DOWN
TECLA_IZQUIERDA = pygame.K_LEFT
TECLA_DERECHA   = pygame.K_RIGHT
TECLA_SELECCION_1 = pygame.K_RETURN
TECLA_SELECCION_2 = pygame.K_SPACE
TECLA_REINICIAR = pygame.K_r
TECLA_SALIR     = pygame.K_ESCAPE
TECLA_INFINITO   = pygame.K_i
TECLA_CAMBIAR_MODO = pygame.K_TAB