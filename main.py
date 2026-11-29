"""Tres en raya: humano contra IA (Minimax con poda alfa-beta).

Ejecutar con:  python main.py
"""
from minimax import ganador, tablero_lleno, elegir_jugada


def mostrar(tablero):
    print()
    for fila in range(3):
        celdas = []
        for col in range(3):
            i = fila * 3 + col
            celdas.append(tablero[i] if tablero[i] != ' ' else str(i + 1))
        print(" " + " | ".join(celdas))
        if fila < 2:
            print("---+---+---")
    print()


def pedir_casilla(tablero):
    while True:
        entrada = input("Tu jugada (1-9): ").strip()
        if entrada.isdigit() and 1 <= int(entrada) <= 9 and tablero[int(entrada) - 1] == ' ':
            return int(entrada) - 1
        print("Casilla no válida u ocupada. Intenta de nuevo.")


def main():
    print("Tres en raya contra la IA (Minimax con poda alfa-beta)")
    respuesta = input("¿Quieres ser X y empezar tú? [s/n]: ").strip().lower()
    humano = 'X' if respuesta.startswith('s') else 'O'
    ia = 'O' if humano == 'X' else 'X'

    tablero = [' '] * 9
    turno = 'X'  # X siempre empieza la partida

    while True:
        mostrar(tablero)
        if ganador(tablero) or tablero_lleno(tablero):
            break

        if turno == humano:
            casilla = pedir_casilla(tablero)
            tablero[casilla] = humano
        else:
            casilla, nodos = elegir_jugada(tablero, ia, usar_poda=True)
            print(f"La IA juega en la casilla {casilla + 1} "
                  f"(evaluó {nodos:,} nodos con poda alfa-beta).")
            tablero[casilla] = ia

        turno = ia if turno == humano else humano

    mostrar(tablero)
    g = ganador(tablero)
    if g == humano:
        print("¡Ganaste! (esto no debería pasar contra Minimax con juego perfecto)")
    elif g == ia:
        print("Gana la IA.")
    else:
        print("Empate.")


if __name__ == "__main__":
    main()
