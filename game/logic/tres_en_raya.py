class TresEnRaya:
    VACIO  = 0
    FICHA_X = 1
    FICHA_O = 2
    
    def __init__(self, tam=3, fichas_para_ganar=3):
        self.tam = tam
        self.fichas_para_ganar = fichas_para_ganar
        self.matriz = self._nueva_matriz()
        self.turno = self.FICHA_X
        self.ganador = self.VACIO
        self.linea_ganadora = []
        self.victorias_x = 0
        self.victorias_o = 0
        self.empates = 0
        self.partidas = 0
        
    def _nueva_matriz(self):
        return [[self.VACIO]*self.tam for _ in range(self.tam)]
        
    def getMatriz(self):
        return self.matriz
        
    def getTurno(self):
        return self.turno
        
    def getGanador(self):
        return self.ganador
        
    def getLineaGanadora(self):
        return self.linea_ganadora
        
    def getEstadisticas(self):
        return {
            "partidas": self.partidas,
            "victorias_x": self.victorias_x,
            "victorias_o": self.victorias_o,
            "empates": self.empates,
        }
        
    def jugar(self, fila, columna):
        if self.ganador != self.VACIO or self.hayEmpate():
            return False
        if self.matriz[fila][columna] != self.VACIO:
            return False
            
        self.matriz[fila][columna] = self.turno
        self.verificarGanador()
        
        if self.ganador != self.VACIO:
            self.partidas += 1
            if self.ganador == self.FICHA_X:
                self.victorias_x += 1
            else:
                self.victorias_o += 1
        elif self.hayEmpate():
            self.partidas += 1
            self.empates += 1
        else:
            self.turno = self.FICHA_O if self.turno == self.FICHA_X else self.FICHA_X
        return True
        
    def verificarGanador(self):
        m = self.matriz
        n = self.tam
        k = self.fichas_para_ganar
        
        # Filas
        for f in range(n):
            for c in range(n - k + 1):
                celda = m[f][c]
                if celda != self.VACIO and all(m[f][c+i] == celda for i in range(k)):
                    self.ganador = celda
                    self.linea_ganadora = [(f, c+i) for i in range(k)]
                    return
        # Columnas
        for c in range(n):
            for f in range(n - k + 1):
                celda = m[f][c]
                if celda != self.VACIO and all(m[f+i][c] == celda for i in range(k)):
                    self.ganador = celda
                    self.linea_ganadora = [(f+i, c) for i in range(k)]
                    return
        # Diagonal principal
        for f in range(n - k + 1):
            for c in range(n - k + 1):
                celda = m[f][c]
                if celda != self.VACIO and all(m[f+i][c+i] == celda for i in range(k)):
                    self.ganador = celda
                    self.linea_ganadora = [(f+i, c+i) for i in range(k)]
                    return
        # Diagonal inversa
        for f in range(n - k + 1):
            for c in range(k - 1, n):
                celda = m[f][c]
                if celda != self.VACIO and all(m[f+i][c-i] == celda for i in range(k)):
                    self.ganador = celda
                    self.linea_ganadora = [(f+i, c-i) for i in range(k)]
                    return 
                    
    def hayEmpate(self):
        if self.ganador != self.VACIO:
            return False
        for fila in self.matriz:
            for casilla in fila:
                if casilla == self.VACIO:
                    return False
        return True
        
    def reiniciar(self):
        self.matriz = self._nueva_matriz()
        self.turno = self.FICHA_X
        self.ganador = self.VACIO
        self.linea_ganadora = []