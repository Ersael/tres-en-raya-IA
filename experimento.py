"""Compara Minimax puro contra Minimax con poda alfa-beta.

Para cada posición mide:
  - nodos evaluados sin poda y con poda
  - tiempo de cálculo
  - si ambos métodos llegan al mismo valor (deben coincidir siempre)

Ejecutar con:  python experimento.py
"""
import math
import time

from minimax import minimax

# Cada posición: (descripción, tablero, jugador en turno)
POSICIONES = [
    ("Tablero vacío (empieza X)",
     [' ', ' ', ' ',
      ' ', ' ', ' ',
      ' ', ' ', ' '], 'X'),
    ("X en el centro (juega O)",
     [' ', ' ', ' ',
      ' ', 'X', ' ',
      ' ', ' ', ' '], 'O'),
    ("X centro, O esquina (juega X)",
     ['O', ' ', ' ',
      ' ', 'X', ' ',
      ' ', ' ', ' '], 'X'),
    ("Posición intermedia (juega O)",
     ['X', 'O', ' ',
      ' ', 'X', ' ',
      'X', ' ', 'O'], 'O'),
]


def medir(tablero, jugador, usar_poda):
    stats = {'nodos': 0}
    inicio = time.perf_counter()
    valor, casilla = minimax(list(tablero), jugador, -math.inf, math.inf, stats, usar_poda)
    tiempo = time.perf_counter() - inicio
    return valor, casilla, stats['nodos'], tiempo


def main():
    encabezado = (f"{'Posición':<32}{'Nodos sin poda':>16}{'Nodos con poda':>16}"
                  f"{'Reducción':>11}{'Tiempo sin (s)':>16}{'Tiempo con (s)':>16}"
                  f"{'Mismo valor':>13}")
    print(encabezado)
    print("-" * len(encabezado))

    for descripcion, tablero, jugador in POSICIONES:
        v_sin, _, n_sin, t_sin = medir(tablero, jugador, usar_poda=False)
        v_con, _, n_con, t_con = medir(tablero, jugador, usar_poda=True)
        reduccion = 100 * (1 - n_con / n_sin)
        mismo = "sí" if v_sin == v_con else "NO"
        print(f"{descripcion:<32}{n_sin:>16,}{n_con:>16,}{reduccion:>10.1f}%"
              f"{t_sin:>16.3f}{t_con:>16.3f}{mismo:>13}")


if __name__ == "__main__":
    main()
