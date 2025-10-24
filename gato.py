import random

# Función para mostrar el tablero
def mostrar_tablero(tablero):
    print("""
      {} | {} | {}
     ---+---+---
      {} | {} | {}
     ---+---+---
      {} | {} | {}
    """.format(tablero[0], tablero[1], tablero[2],
               tablero[3], tablero[4], tablero[5],
               tablero[6], tablero[7], tablero[8]))

# Función para verificar si hay un ganador
def verificar_ganador(tablero, jugador):
    combinaciones_ganadoras = [
        (0, 1, 2),  # fila 1
        (3, 4, 5),  # fila 2
        (6, 7, 8),  # fila 3
        (0, 3, 6),  # columna 1
        (1, 4, 7),  # columna 2
        (2, 5, 8),  # columna 3
        (0, 4, 8),  # diagonal
        (2, 4, 6)   # diagonal
    ]
    for a, b, c in combinaciones_ganadoras:
        if tablero[a] == tablero[b] == tablero[c] == jugador:
            return True
    return False

# Función para verificar si el tablero está lleno
def tablero_lleno(tablero):
    return all(casilla != " " for casilla in tablero)

# Función para el movimiento del jugador
def movimiento_jugador(tablero, jugador):
    while True:
        try:
            pos = int(input(f"Jugador {jugador}, elige una posición (1-9): ")) - 1
            if pos < 0 or pos > 8:
                print("Debes ingresar un número del 1 al 9.")
            elif tablero[pos] != " ":
                print("Esa casilla ya está ocupada.")
            else:
                tablero[pos] = jugador
                break
        except ValueError:
            print("Ingresa un número válido.")

# Función para el movimiento del CPU
def movimiento_cpu(tablero):
    posiciones_disponibles = [i for i in range(9) if tablero[i] == " "]
    pos = random.choice(posiciones_disponibles)
    tablero[pos] = "O"
    print(f"\n La CPU coloca en la posición {pos + 1}")

# Juego principal
def jugar():
    print("🎮 Bienvenido al juego del Gato y el Ratón (Tic Tac Toe)")
    print("Elige el modo de juego:")
    print("1. Jugar contra otro jugador")
    print("2. Jugar contra la CPU")

    modo = input("Selecciona una opción (1 o 2): ")
    tablero = [" "] * 9
    jugador_actual = "X"

    while True:
        mostrar_tablero(tablero)

        if modo == "2" and jugador_actual == "O":
            movimiento_cpu(tablero)
        else:
            movimiento_jugador(tablero, jugador_actual)

        # Verificar ganador
        if verificar_ganador(tablero, jugador_actual):
            mostrar_tablero(tablero)
            if modo == "2" and jugador_actual == "O":
                print("¡La CPU gana!")
            else:
                print(f"¡Jugador {jugador_actual} gana!")
            break

        # Verificar empate
        if tablero_lleno(tablero):
            mostrar_tablero(tablero)
            print("¡Empate!")
            break

        # Cambiar turno
        jugador_actual = "O" if jugador_actual == "X" else "X"

# Ejecutar el juego
jugar()
