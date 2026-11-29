"""Minimax con poda alfa-beta para tres en raya.

Representación del tablero: lista de 9 casillas con 'X', 'O' o ' '.
Las casillas se numeran del 0 al 8, de izquierda a derecha y de arriba abajo:

    0 | 1 | 2
    ---------
    3 | 4 | 5
    ---------
    6 | 7 | 8

X es el jugador MAX (busca puntaje +1) y O es el jugador MIN (busca puntaje -1).
El puntaje siempre se mide desde la perspectiva de X.
"""
import math

LINEAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),   # filas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),   # columnas
    (0, 4, 8), (2, 4, 6),              # diagonales
]


def ganador(tablero):
    """Devuelve 'X', 'O' o None si todavía no hay ganador."""
    for a, b, c in LINEAS:
        if tablero[a] != ' ' and tablero[a] == tablero[b] == tablero[c]:
            return tablero[a]
    return None


def tablero_lleno(tablero):
    return ' ' not in tablero


def minimax(tablero, jugador, alpha, beta, stats, usar_poda=True):
    """Devuelve (puntaje, mejor_casilla) para el jugador que está en turno.

    stats['nodos'] acumula cuántos nodos del árbol de juego se evalúan.
    Si usar_poda es False, el algoritmo es Minimax puro (sin recortar ramas).
    """
    stats['nodos'] += 1

    g = ganador(tablero)
    if g == 'X':
        return 1, None
    if g == 'O':
        return -1, None
    if tablero_lleno(tablero):
        return 0, None

    mejor_casilla = None

    if jugador == 'X':  # nodo MAX
        mejor = -math.inf
        for i in range(9):
            if tablero[i] == ' ':
                tablero[i] = 'X'
                puntaje, _ = minimax(tablero, 'O', alpha, beta, stats, usar_poda)
                tablero[i] = ' '
                if puntaje > mejor:
                    mejor, mejor_casilla = puntaje, i
                alpha = max(alpha, mejor)
                if usar_poda and alpha >= beta:
                    break  # poda: MIN nunca permitiría llegar aquí
    else:  # nodo MIN
        mejor = math.inf
        for i in range(9):
            if tablero[i] == ' ':
                tablero[i] = 'O'
                puntaje, _ = minimax(tablero, 'X', alpha, beta, stats, usar_poda)
                tablero[i] = ' '
                if puntaje < mejor:
                    mejor, mejor_casilla = puntaje, i
                beta = min(beta, mejor)
                if usar_poda and alpha >= beta:
                    break  # poda: MAX ya tiene una opción mejor en otro lado

    return mejor, mejor_casilla


def elegir_jugada(tablero, jugador, usar_poda=True):
    """Devuelve (casilla_elegida, nodos_evaluados) para el jugador dado."""
    stats = {'nodos': 0}
    _, casilla = minimax(list(tablero), jugador, -math.inf, math.inf, stats, usar_poda)
    return casilla, stats['nodos']
