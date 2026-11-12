import random

def comprueba_choque(serpiente: list[tuple[int, int]], paredes: list[list[tuple[int, int]]], otra_serpiente: list[tuple[int, int]]) -> bool:
    '''
    Comprueba si la serpiente se ha chocado consigo misma, con las paredes o con la otra serpiente. Tenga en cuenta
    que la serpiente avanza siempre por su cabeza, que está situada en la 
    primera posición de la lista.

    Parámetros:
    serpiente: Lista de tuplas representando las posiciones (columna, fila) de cada segmento de la serpiente.
    paredes: Lista de listas de tuplas representando las posiciones (columna, fila) de los segmentos de las paredes.
    otra_serpiente: Lista de tuplas representando las posiciones (columna, fila) de la otra serpiente.

    Devuelve:
    True si la serpiente se ha chocado consigo misma, con las paredes o con la otra serpiente, False en caso contrario.
    '''    
    for elm in range(1,len(serpiente)):
            if serpiente[0] == serpiente[elm]:
                return True
    for pa in paredes:
        if len(pa) == 0:
                continue
        if serpiente[0] in pa:
            return True 

    
        
    return False 

def ha_comido_serpiente(serpiente: list[tuple[int, int]], posicion_comida: tuple[int, int]) -> bool:
    '''
    Comprueba si la cabeza de la serpiente está en la misma posición que la comida.

    Parámetros:
    serpiente: Lista de tuplas representando las posiciones (columna, fila) de la serpiente.
    posicion_comida: Tupla representando la posición de la comida (columna, fila).

    Devuelve:
    True si la cabeza de la serpiente está en la misma posición que la comida, False en caso contrario.
    '''
    # TODO: Copia tu solución anterior
    if serpiente[0] == posicion_comida:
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
        
def genera_comida_aleatoria(serpiente_jugador: list[tuple[int, int]], serpiente_ia: list[tuple[int, int]], paredes: list[list[tuple[int, int]]], filas: int, columnas: int) -> tuple[int, int]:
     '''
     Genera una posición aleatoria para la comida que no esté en la misma posición que las serpientes o las paredes.

     Parámetros:
     serpiente_jugador: Lista de tuplas representando las posiciones (columna, fila) de la serpiente.
     serpiente_ia: Lista de tuplas representando las posiciones (columna, fila) de la otra serpiente.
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
          if (comida_x,comida_y) in serpiente_jugador:
             IsPosOk = False
          if (comida_x,comida_y) in serpiente_ia:
                       IsPosOk = False

     return (comida_x, comida_y)

def mueve_serpiente(serpiente: list[tuple[int, int]], direccion: str, filas: int, columnas: int) -> None:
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

def decide_movimiento_ia(serpiente_rival: list[tuple[int, int]], serpiente_jugador: list[tuple[int, int]],
    paredes: list[list[tuple[int, int]]], posicion_comida: tuple[int, int],
    filas: int, columnas: int) -> str:
    '''
    Decide la dirección de movimiento de la serpiente rival, intentando elegir la que más 
    le acerque a la comida sin chocar.

    Parámetros:
    serpiente_rival: lista de posiciones (columna, fila) de la serpiente rival.
    serpiente_jugador: lista de posiciones de la serpiente del jugador.
    paredes: lista de listas de posiciones de las paredes.
    posicion_comida: posición actual de la comida.
    filas, columnas: tamaño del tablero.

    Devuelve:
    Dirección elegida: 'Left', 'Right', 'Up' o 'Down'.    
    '''
    # Construiremos una lista de (distancia_a_la_comida, direccion)
    opciones = []
    for d in ("Up", "Down", "Left", "Right"):
        # TODO: Haz una copia de la serpiente rival y muévela en la dirección d
        copy_de_rival = serpiente_rival.copy()
        mueve_serpiente(copy_de_rival,d,filas,columnas)
        # TODO: Si la copia no se ha chocado
        if not comprueba_choque(copy_de_rival,paredes,serpiente_jugador):
            # TODO: Calcula la distancia de la cabeza a la comida
            # Usa la distancia Manhattan: valor absoluto de la diferencia en x + valor absoluto de la diferencia de y
            distancia = abs(copy_de_rival[0][0] - posicion_comida[0]) + abs(copy_de_rival[0][1] - posicion_comida[1])    
            # TODO: Añade a la lista opciones una tuplºa con la distancia y la dirección
            newopcion = (distancia,d)
            opciones.append(newopcion)
    # TODO: Si no hay opciones válidas, devolvemos "Up" por defecto
    if len(opciones) == 0 :
         return "Up"
    # TODO: Devolvemos la dirección que minimiza la distancia a la comida
    opcion_minima = opciones[0]
    for i in opciones:
        if opcion_minima[0] > i[0]:
              opcion_minima = i

    return opcion_minima[1] 

