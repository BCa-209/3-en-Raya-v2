import pygame
import numpy as np

# Inicialización de audio previa
pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()

# Dimensiones de la pantalla
ANCHO = 500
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

# Generador de FX por Software
def generar_sonido(frecuencia=440, duracion=0.1, volumen=0.3, forma="sine"):
    sample_rate = 44100
    n_samples = int(sample_rate * duracion)
    t = np.linspace(0, duracion, n_samples, endpoint=False)
    if forma == "sine":
        wave = np.sin(2 * np.pi * frecuencia * t)
    elif forma == "square":
        wave = np.sign(np.sin(2 * np.pi * frecuencia * t))
    elif forma == "noise":
        wave = np.random.uniform(-1, 1, n_samples)
    else:
        wave = np.sin(2 * np.pi * frecuencia * t)
        
    fade = np.linspace(1.0, 0.0, n_samples)
    wave = (wave * fade * volumen * 32767).astype(np.int16)
    wave_stereo = np.column_stack((wave, wave))  # mono → estéreo
    sound = pygame.sndarray.make_sound(wave_stereo)
    return sound

# Instancias de Efectos de Sonido
SND_CURSOR   = generar_sonido(300,  0.05, 0.2, "square")
SND_FICHA    = generar_sonido(520,  0.12, 0.4, "sine")
SND_VICTORIA = generar_sonido(880,  0.45, 0.5, "sine")
SND_EMPATE   = generar_sonido(220,  0.35, 0.4, "square")
SND_ERROR    = generar_sonido(150,  0.08, 0.3, "square")