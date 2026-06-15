import pygame
import sys
from core.escena_base import Escena
from game.entities.tablero import Tablero
from game.entities.cursor import Cursor
from game.entities.fichas import X, O
from game.logic.tres_en_raya import TresEnRaya
from assets.audio import SND_CURSOR, SND_FICHA, SND_VICTORIA, SND_EMPATE, SND_ERROR
from config import (
    NEON_ROSA, NEON_CYAN, NEON_AMAR, NEON_VERDE, NEON_NARAN, BLANCO, GRIS_MED,
    TECLA_ARRIBA, TECLA_ABAJO, TECLA_IZQUIERDA, TECLA_DERECHA,
    TECLA_SELECCION_1, TECLA_SELECCION_2, TECLA_REINICIAR, TECLA_SALIR, TECLA_INFINITO, TECLA_CAMBIAR_MODO
)

class EscenaTresEnRaya(Escena):
    def __init__(self, tam_tablero=3):
        self.e = 28
        self.tam_tablero = tam_tablero
        self.modo_infinito = False  # Estado por defecto de la regla infinita
        self._inicializar_escena()

    def _inicializar_escena(self):
        e = self.e
        n = self.tam_tablero
        self.tablero = Tablero(30, 60, e, n)
        self.tablero.setColor(NEON_CYAN)
        self.cursor = Cursor(n//2, n//2)
        self.juego = TresEnRaya(n, infinito=self.modo_infinito)
        self.fichas_graficas = {}   # Mapeo posicional (fila, col) -> Instancia gráfica
        
        # Indicadores laterales de turno
        self.xTurno = X(420, 70, e)
        self.xTurno.setColor(NEON_ROSA)
        self.xTurno.escala_anim = 1.0
        self.xTurno.apareciendo = False

        self.oTurno = O(500, 70, e)
        self.oTurno.setColor(NEON_CYAN)
        self.oTurno.escala_anim = 1.0
        self.oTurno.apareciendo = False
        self.inc_turno = 0.5
        
        self.parpadeo_timer = 0
        self.parpadeo_estado = True
        self.fuente_grande = pygame.font.SysFont("consolas", 32, bold=True)
        self.fuente_media  = pygame.font.SysFont("consolas", 20)
        self.fuente_small  = pygame.font.SysFont("consolas", 16)
 
    def input(self, evento):
        if evento.type != pygame.KEYDOWN:
            return
        n = self.tam_tablero - 1
 
        if evento.key == TECLA_ARRIBA:
            self.cursor.moverArriba()
            SND_CURSOR.play() 
        elif evento.key == TECLA_ABAJO:
            self.cursor.moverAbajo(n)
            SND_CURSOR.play()
        elif evento.key == TECLA_IZQUIERDA:
            self.cursor.moverIzquierda()
            SND_CURSOR.play()
        elif evento.key == TECLA_DERECHA:
            self.cursor.moverDerecha(n)
            SND_CURSOR.play()
        elif evento.key == TECLA_SELECCION_1 or evento.key == TECLA_SELECCION_2:
            fila = self.cursor.getFila()
            col  = self.cursor.getColumna()
            ok   = self.juego.jugar(fila, col)
            if ok:
                SND_FICHA.play()
                x = self.tablero.x + col * 3 * self.e
                y = self.tablero.y + fila * 3 * self.e
                turno_jugado = self.juego.getMatriz()[fila][col]
                
                if turno_jugado == TresEnRaya.FICHA_X:
                    f = X(x, y, self.e)
                    f.setColor(NEON_ROSA)
                else:
                    f = O(x, y, self.e)
                    f.setColor(NEON_CYAN)
                f.escala_anim = 0.01
                f.apareciendo = True
                self.fichas_graficas[(fila, col)] = f

                # Sincronización de modo infinito (Remueve del render las fichas eliminadas)
                matriz_logica = self.juego.getMatriz()
                eliminadas = [pos for pos in self.fichas_graficas if matriz_logica[pos[0]][pos[1]] == TresEnRaya.VACIO]
                for pos in eliminadas:
                    self.fichas_graficas.pop(pos)

                if self.juego.getGanador() != TresEnRaya.VACIO or self.juego.hayEmpate():
                    if self.juego.getGanador() != TresEnRaya.VACIO:
                        SND_VICTORIA.play()
                    elif self.juego.hayEmpate():
                        SND_EMPATE.play()
                    self.juego.registrar_resultado()
            else:
                SND_ERROR.play()

        elif evento.key == TECLA_REINICIAR:
            self.juego.reiniciar()
            self.fichas_graficas = {}
            self.cursor = Cursor(self.tam_tablero//2, self.tam_tablero//2)
            self.parpadeo_timer = 0
            self.parpadeo_estado = True

        elif evento.key == TECLA_CAMBIAR_MODO:
            est = self.juego.getEstadisticas()

            tamaños = [3, 4, 5, 6]
            indice = tamaños.index(self.tam_tablero)
            self.tam_tablero = tamaños[(indice + 1) % len(tamaños)]

            self._inicializar_escena()

            self.juego.partidas_jugadas = est["partidas"]
            self.juego.victorias_x = est["victorias_x"]
            self.juego.victorias_o = est["victorias_o"]
            self.juego.empates = est["empates"]

        elif evento.key == TECLA_INFINITO:
            self.modo_infinito = not self.modo_infinito
            self.fichas_graficas = {}
            self.juego.reiniciar_juego_completo(nuevo_infinito=self.modo_infinito)
            self.parpadeo_timer = 0
            self.parpadeo_estado = True
        
    def update(self):
        self.cursor.update()
        for ficha in self.fichas_graficas.values():
            if ficha.apareciendo:
                ficha.escala_anim += 0.07
                if ficha.escala_anim >= 1.0:
                    ficha.escala_anim = 1.0
                    ficha.apareciendo = False 
                    
        ganador = self.juego.getGanador()
        empate  = self.juego.hayEmpate()

        if ganador != TresEnRaya.VACIO or empate:
            self.parpadeo_timer += 1
            if self.parpadeo_timer >= 18:
                self.parpadeo_timer = 0
                self.parpadeo_estado = not self.parpadeo_estado
            return 
            
        turno = self.juego.getTurno()
        if turno == TresEnRaya.FICHA_X:
            self.xTurno.e += self.inc_turno
            if self.xTurno.e >= self.e * 0.75 or self.xTurno.e <= self.e * 0.4:
                self.inc_turno = -self.inc_turno
            self.xTurno.alfa += 1.2
        else:
            self.oTurno.e += self.inc_turno
            if self.oTurno.e >= self.e * 0.75 or self.oTurno.e <= self.e * 0.4:
                self.inc_turno = -self.inc_turno

    def render(self, pantalla):
        n   = self.tam_tablero
        e   = self.e
        
        s_titulo = self.fuente_grande.render("Tres en Raya Pro+", True, NEON_AMAR)
        rect_titulo = s_titulo.get_rect(center=(250, 18))  # X=250 (Mitad de la pantalla), Y=18
        pantalla.blit(s_titulo, rect_titulo)
        
        # Renderizado del Subtítulo Dinámico
        if self.modo_infinito:
            txt_modo = "Modo Infinito"
            col_modo = NEON_VERDE
        else:
            txt_modo = f"Modo {n}x{n}"
            col_modo = BLANCO
            
        s_sub = self.fuente_small.render(txt_modo, True, col_modo)
        rect_sub = s_sub.get_rect(center=(250, 42))  # Ajustado verticalmente justo debajo del título
        pantalla.blit(s_sub, rect_sub)
        # ------------------------------------------------------------------
        
        # Renderizado del Tablero y el Cursor
        self.tablero.render(pantalla)
        
        cx = self.tablero.x + self.cursor.getColumna() * 3 * e
        cy = self.tablero.y + self.cursor.getFila()    * 3 * e
        color_cursor = NEON_ROSA if self.juego.getTurno() == TresEnRaya.FICHA_X else NEON_CYAN
        self.cursor.render(pantalla, cx, cy, e, color_cursor)
        
        # Renderizado de fichas y efectos de parpadeo
        linea_gan = self.juego.getLineaGanadora()
        for (fila, col), ficha in self.fichas_graficas.items():
            en_linea = (fila, col) in linea_gan
            if en_linea:
                if self.parpadeo_estado:
                    ficha.setColor(NEON_AMAR)
                else:
                    ficha.setColor(NEON_VERDE)
            ficha.render(pantalla)
            
        self._render_ui(pantalla)
        if self.juego.getGanador() != TresEnRaya.VACIO or self.juego.hayEmpate():
            self._render_fin(pantalla, self.juego.getGanador(), self.juego.hayEmpate())
 
    def _render_ui(self, pantalla):
        e   = self.e
        n   = self.tam_tablero
        ancho_tablero = n * 3 * e
        ox  = self.tablero.x + ancho_tablero + 25
        oy  = self.tablero.y 
        
        turno = self.juego.getTurno()
        ganador = self.juego.getGanador()
        empate  = self.juego.hayEmpate()

        if ganador == TresEnRaya.VACIO and not empate:
            lbl = "TURNO:"
            txt_turno = " X " if turno == TresEnRaya.FICHA_X else " O "
            color_t   = NEON_ROSA if turno == TresEnRaya.FICHA_X else NEON_CYAN
            s_lbl = self.fuente_media.render(lbl, True, BLANCO)
            s_val = self.fuente_grande.render(txt_turno, True, color_t)
            pantalla.blit(s_lbl, (ox, oy))
            pantalla.blit(s_val, (ox, oy + 22))
            
        est = self.juego.getEstadisticas()
        oy2 = oy + 80
        pantalla.blit(self.fuente_media.render("ESTADÍSTICAS", True, NEON_AMAR), (ox, oy2))
        oy2 += 24
        items = [
            (f"X gana: {est['victorias_x']}", NEON_ROSA),
            (f"O gana: {est['victorias_o']}", NEON_CYAN),
            (f"Empate: {est['empates']}",     NEON_VERDE),
            (f"Total:  {est['partidas']}",    BLANCO),
        ]
        for txt, col in items:
            pantalla.blit(self.fuente_small.render(txt, True, col), (ox, oy2))
            oy2 += 20
            
        oy2 += 10
        s_tam = self.fuente_small.render(f"Tablero: {n}×{n}", True, GRIS_MED)
        pantalla.blit(s_tam, (ox, oy2))
        
        oy2 += 18
        txt_modo = "Modo: Infinito" if self.modo_infinito else "Modo: Clásico"
        col_modo = NEON_VERDE if self.modo_infinito else GRIS_MED
        s_modo = self.fuente_small.render(txt_modo, True, col_modo)
        pantalla.blit(s_modo, (ox, oy2))
        
        oy2 += 24
        controles = [
            ("↑↓←→          Mover",  GRIS_MED),
            ("ENTER/SPACE   Jugar",   GRIS_MED),
            ("R             Reiniciar", GRIS_MED),
            ("TAB           3×3 / 4×4 / 5×5", GRIS_MED),
            ("I             Modo Inf.", GRIS_MED),
        ]
        for txt, col in controles:
            pantalla.blit(self.fuente_small.render(txt, True, col), (ox, oy2))
            oy2 += 17
 
    def _render_fin(self, pantalla, ganador, empate):
        overlay = pygame.Surface((300, 110), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        ox = 20
        oy = self.tablero.y + self.tam_tablero * 3 * self.e + 12
        pantalla.blit(overlay, (ox, oy))
 
        if ganador != TresEnRaya.VACIO:
            nombre  = "X" if ganador == TresEnRaya.FICHA_X else "O"
            color_g = NEON_ROSA if ganador == TresEnRaya.FICHA_X else NEON_CYAN
            s1 = self.fuente_grande.render(f"¡GANÓ  {nombre}!", True, color_g)
            pantalla.blit(s1, (ox + 10, oy + 8))
        else:
            s1 = self.fuente_grande.render("¡EMPATE!", True, NEON_NARAN)
            pantalla.blit(s1, (ox + 10, oy + 8))
 
        s2 = self.fuente_media.render("Presiona R para reiniciar", True, BLANCO)
        pantalla.blit(s2, (ox + 10, oy + 52))
        s3 = self.fuente_small.render("TAB para cambiar tamaño de tablero", True, GRIS_MED)
        pantalla.blit(s3, (ox + 10, oy + 78))