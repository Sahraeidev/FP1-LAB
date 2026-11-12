import random

def ha_comido_serpiente(serpiente: list[tuple[int, int]], posicion_comida: tuple[int, int]) -> bool:
    '''
    Comprueba si la cabeza de la serpiente está en la misma posición que la comida.

    Parámetros:
    serpiente: Lista de tuplas representando las posiciones (columna, fila) de la serpiente.
    posicion_comida: Tupla representando la posición de la comida (columna, fila).

    Devuelve:
    True si la cabeza de la serpiente está en la misma posición que la comida, False en caso contrario.
    '''
    # TODO: Ejercicio 1

    if serpiente[0] == posicion_comida:
        return True
    
    return False

def comprueba_choque(serpiente: list[tuple[int, int]], paredes: list[list[tuple[int, int]]]) -> bool:
    '''
    Comprueba si la serpiente se ha chocado consigo misma o con las paredes. Tenga en cuenta
    que la serpiente avanza siempre por su cabeza, que está situada en la 
    primera posición de la lista.

    Parámetros:
    serpiente: Lista de tuplas representando las posiciones (columna, fila) de cada segmento de la serpiente.
    paredes: Lista de listas de tuplas representando las posiciones (columna, fila) de los segmentos de las paredes.

    Devuelve:
    True si la serpiente se ha chocado consigo misma o con las paredes, False en caso contrario.
    '''
    # TODO: Ejercicio 2
    for elm in range(1,len(serpiente)):
            if serpiente[0] == serpiente[elm]:
                return True
            
    
    
    for pa in paredes:
        if len(pa) == 0:
                continue
        if serpiente[0] in pa:
            return True 

    
        
    return False 

def crece_serpiente(serpiente: list[tuple[int, int]]) -> None:
    '''
    Hace crecer la serpiente añadiendo duplicando la posición de la cola

    Parámetros:
    serpiente: Lista de tuplas representando las posiciones (columna, fila) de la serpiente.
    '''
    Tail = serpiente[len(serpiente)-1]
    serpiente = serpiente.append(Tail)

def genera_comida_aleatoria(serpiente: list[tuple[int, int]], paredes: list[list[tuple[int, int]]], filas: int, columnas: int) -> tuple[int, int]:
     '''
     Genera una posición aleatoria para la comida que no esté en la misma posición que la serpiente o las paredes.

     Parámetros:
     serpiente: Lista de tuplas representando las posiciones (columna, fila) de la serpiente.
     paredes: Lista de listas de tuplas representando las posiciones (columna, fila) de los segmentos de las paredes.
     filas: Número de filas en el tablero de juego.
     columnas: Número de columnas en el tablero de juego.

     Devuelve:
     Posición aleatoria para la comida (columna, fila).
     '''
     comida_x = -1
     comida_y = -1
     # TODO: Ejercicio 4
     
     IsPosOk = False
     while not IsPosOk:
          IsPosOk = True
          comida_y = random.randint(0,filas-1)
          comida_x = random.randint(0,columnas-1)
          for p in paredes:
               if (comida_x,comida_y) in p:
                    IsPosOk = False
          if (comida_x,comida_y) in serpiente:
             IsPosOk = False


     return (comida_x, comida_y)

def mueve_serpiente(serpiente: list[tuple[int, int]], direccion: str, filas: int, columnas: int) -> None:
    '''
    Mueve la serpiente en el tablero según la dirección dada. El tablero es circular, lo que significa
    que si la serpiente se sale por la derecha, debe aparecer por la izquierda, y viceversa (y lo 
    mismo si se sale por arriba o por abajo).

    Parámetros:
    serpiente: Lista de tuplas representando las posiciones (columna, fila) de la serpiente.
    direccion: Dirección en la que se debe mover la serpiente ('Left', 'Right', 'Down', 'Up').
    filas: Número de filas en el tablero de juego.
    columnas: Número de columnas en el tablero de juego.
    '''
    movimiento = (0,0)
    if direccion == "Left":
         movimiento = (-1,0)
    elif direccion == "Right":
         movimiento = (1,0)
    elif direccion == "Up":
         movimiento = (0,-1)
    elif direccion == "Down":
         movimiento = (0,1)

    for indice in range(len(serpiente)-1,0,-1):
         serpiente[indice] = serpiente[indice-1]

    pos = (serpiente[0][0] + movimiento[0], serpiente[0][1] + movimiento[1])
    newpos = pos
    if newpos[0] == columnas:
         newpos = (pos[0]-columnas,pos[1])
    elif newpos[0] == -1:
         newpos = (pos[0]+columnas,pos[1])

    if newpos[1] == filas:
         newpos = (pos[0],pos[1]-filas)
    elif newpos[1] == -1:
        newpos = (pos[0],pos[1]+filas)

    serpiente[0] = newpos
    




