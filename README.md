# Tres en raya con Minimax y poda alfa-beta

Proyecto de la materia de Inteligencia Artificial. Un agente juega tres en raya contra una persona usando el algoritmo Minimax con poda alfa-beta, y un experimento compara cuántos nodos evalúa con y sin poda.

## Enfoque de Russell y Norvig

**Actuar racionalmente.** El agente elige la jugada que maximiza su utilidad suponiendo que el oponente también juega de forma óptima. No intenta imitar el razonamiento humano ni pasar por humano; su criterio es la función de utilidad (+1 gana, 0 empate, -1 pierde).

## Técnica

- **Minimax:** explora el árbol de juego completo desde la posición actual. En los nodos de X se elige el máximo puntaje y en los de O el mínimo.
- **Poda alfa-beta:** mantiene dos cotas, alfa (mejor puntaje garantizado para MAX) y beta (mejor puntaje garantizado para MIN). Si alfa es mayor o igual que beta, la rama restante no puede cambiar la decisión y se descarta. El resultado es el mismo que con Minimax puro, pero con menos nodos evaluados.

## Estructura

```
minimax.py      Lógica del juego y algoritmo Minimax con poda (flag para activarla)
main.py         Juego interactivo: humano contra IA
experimento.py  Compara nodos y tiempo con y sin poda en cuatro posiciones
README.md
```

## Requisitos

- Python 3.8 o superior.
- No usa librerías externas.

## Cómo ejecutar

Juego:

```bash
python main.py
```

Experimento:

```bash
python experimento.py
```

El tablero se numera así:

```
1 | 2 | 3
---+---+---
4 | 5 | 6
---+---+---
7 | 8 | 9
```

## Resultados

Pega aquí la salida de `python experimento.py` después de correrlo en tu equipo.

```
(completar)
```
