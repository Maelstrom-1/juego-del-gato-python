# juego del gato

def imprimir_tablero(tablero):
    print()
    print(f" {tablero[0]}  | {tablero[1]} | {tablero[2]} ")
    print("---+---+---")
    print(f" {tablero[3]}  | {tablero[4]} | {tablero[5]} ")
    print("---+---+---")
    print(f" {tablero[6]}  | {tablero[7]} | {tablero[8]} ")
    print()
    
def verificar_ganador(tablero, jugador):
    combinaciones= [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # filas
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # columnas
        [0, 4, 8], [2, 4, 6]             # diagonales
    ]
    
    for combo in combinaciones:
        if all(tablero[i] == jugador for i in combo):
            return True
    return False

def juego():
    tablero = [' ' for _ in range(9)]
    jugador_actual = 'X'
    turnos =  0
    
    while True:
        imprimir_tablero(tablero)
        try:
            movimiento = int(input(f"Jugador {jugador_actual}, elige tu posicion (1-9): ")) -1
        except ValueError:
            print("Entrada invalida. usa numeros del 1 al 9.")
            continue
        if movimiento < 0 or movimiento > 8: 
            print("posicion fuera de rango.")
            continue
        
        tablero[movimiento] = jugador_actual
        turnos += 1
        
        if verificar_ganador(tablero, jugador_actual):
            imprimir_tablero(tablero)
            print(f"Felicidades, Jugador {jugador_actual} ha ganado!")
            break
        elif turnos == 9: 
            imprimir_tablero(tablero)
            print("empate!")
            break
        
        # cambiar de jugador
        jugador_actual = "O" if jugador_actual == "X" else "X"
#ejecutar juego
juego()