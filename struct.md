# Tres en Raya Pro+

## Descripción del Proyecto

**Tres en Raya Pro+** es una evolución del clásico juego de tres en raya, desarrollado como parte de un trabajo académico sobre arquitectura de videojuegos.  
El proyecto demuestra cómo extender una base existente añadiendo mejoras visuales, lógica avanzada, animaciones, efectos de fin de partida y sonidos, respetando una arquitectura limpia y modular.

La arquitectura está separada en tres grandes bloques:
- **Motor genérico (`core/`)** – Reutilizable para otros juegos.
- **Componentes específicos del juego (`game/`)** – Lógica, entidades gráficas y escenas.
- **Punto de entrada y configuración** – `main.py` y `config.py`.

---

## Estructura del Proyecto

``` text
3_en_raya/
│
├── core/
│   ├── entidad_base.py
│   └── escena.py
│
├── game/
│   ├── entities/
│   │   ├── tablero.py
│   │   ├── cursor.py
│   │   └── fichas.py
│   ├── logic/
│   │   └── tres_en_raya.py
│   └── scenes/
│       └── escena_juego.py
│
├── config.py
└── main.py
```
    
