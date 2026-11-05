import random

def crear_tablero(filas: int, columnas: int) -> list[list[bool]]:

    tablero = list(list([False for i in range(columnas)]) for j in range(filas))
    """
    Crea un nuevo tablero vacío, con todas las células muertas.
    Parametros:
        filas (int): Número de filas del tablero.
        columnas (int): Número de columnas del tablero.
    Devuelve:
        Una lista de listas con todos los elementos False.
    """
    return tablero
def crear_tablero_aleatorio(filas: int, columnas: int, probabilidad_vida: float) -> list[list[bool]]:
    lista = crear_tablero(filas,columnas)
    for i in range(filas):
        for j in range(columnas):
            numero_aleatorio = random.random()%100
            if numero_aleatorio < probabilidad_vida:
                lista[i][j] = True
            else:
                lista[i][j] = False

    return lista
    """
    Crea un tablero con células vivas distribuidas aleatoriamente.

    Parámetros:
        filas (int): Número de filas del tablero.
        columnas (int): Número de columnas del tablero.
        probabilidad_vida (float): Un valor entre 0.0 y 1.0 que representa la
                                   probabilidad de que una célula esté viva.

    Devuelve:
        Una lista de listas que representa el tablero con células vivas (True) y muertas (False).
    """
def insertar_patron(tablero: list[list[bool]], patron: list[list[bool]], pos_fila: int, pos_col: int):
    for i in range(len(patron)):
        if i + pos_fila >= len(tablero):
            break
        for j in range(len(patron[i])):      
            if j + pos_col >= len(tablero[i]):
                break    
            tablero[i+ pos_fila][j + pos_col] = patron[i][j]
        
    return tablero
    """
    Inserta un patrón (una pequeña matriz) en el tablero en una posición dada.
    Parámetros:
        tablero (list[list[bool]]): El tablero donde se insertará el patrón.
        patron (list[list[bool]]): El patrón a insertar.
        pos_fila (int): La fila en la que se insertará la esquina superior izquierda del patrón.
        pos_col (int): La columna en la que se insertará la esquina superior izquierda del patrón.
    """
def contar_vecinos(tablero: list[list[bool]], fila: int, col: int) -> int:
    numero_de_vivos = 0
    for i in range(fila-1,fila+2):
        for j in range(col - 1,col + 2):
            if i == fila and j == col:
                continue
            new_i = i
            new_j = j
            if i >= len(tablero):
                new_i= i - len(tablero)
            if j >= len(tablero[new_i]):
                new_j= j - len(tablero[new_i])

            if tablero[new_i][new_j]:
                numero_de_vivos+=1

    return numero_de_vivos
    """
    Cuenta el número de vecinos vivos de una célula en la posición (fila, col).
    El tablero es toroidal, lo que significa que los bordes se conectan.
    Parámetros:
        tablero (list[list[bool]]): El tablero actual.
        fila (int): La fila de la célula.
        col (int): La columna de la célula.
    Devuelve:
        El número de vecinos vivos (int).
    """
    # TODO: Ejercicio 4
    pass

def calcular_siguiente_generacion(tablero) -> list[list[bool]]:    
    res = [[]]
    for fila in enumerate(tablero):
        res.append(tablero[fila])
        for col in enumerate(tablero[fila]):
            res[fila].append(tablero[fila][col])
            vecinos_vivos = contar_vecinos(tablero,fila,col)
            if tablero[fila][col]:
                if vecinos_vivos == (2 or 3):
                    tablero[fila][col] = False
                elif vecinos_vivos > 1:
                    tablero[fila][col] = True


    """
    Calcula el estado del tablero en el siguiente paso de tiempo basándose en las reglas
    del Juego de la Vida.
    Parámetros:
        tablero (list[list[bool]]): El tablero actual.
    Devuelve:
        Una nueva lista de listas que representa el tablero en la siguiente generación.
    """
