from collections import namedtuple, Counter, defaultdict
from datetime import date

# Nombres de los días de la semana
DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

Mensaje = namedtuple('Mensaje', ['fecha', 'hora', 'usuario', 'texto'])

def calcula_rango_fechas(mensajes: list[Mensaje])-> tuple[date, date] | None:
    
    """
    Devuelve el rango de fechas de los mensajes recibidos.

    Parametros:
    mensajes (list[Mensaje]): Lista de mensajes (ordenados cronológicamente).

    Devuelve:
    tuple[date, date] | None: Tupla con la fecha del primer y último mensaje, o None si la lista está vacía.
    """
    if len(mensajes) == 0:
        return None
    return (mensajes[0].fecha,mensajes[-1].fecha)
def filtra_mensajes_por_fechas(mensajes: list[Mensaje], fecha_inicio: date|None=None, fecha_fin: date|None=None) -> list[Mensaje]:
    """
    Filtra los mensajes comprendidos entre dos fechas (inclusive). Si
    alguna de las fechas es None, no se aplica ese límite.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    fecha_inicio (date|None): Fecha de inicio (inclusive) o None.
    fecha_fin (date|None): Fecha de fin (inclusive) o None.

    Devuelve:
    list[Mensaje]: Lista de mensajes filtrados.
    """
    filtera = []
    for men in mensajes:
        if fecha_inicio != None and fecha_fin != None:
            if men.fecha <= fecha_fin and men.fecha >= fecha_inicio:
                filtera.append(men)
        elif fecha_fin == None and fecha_inicio != None:
            if men.fecha >= fecha_inicio:
                filtera.append(men)
        elif fecha_inicio == None and fecha_fin != None:
            if men.fecha <= fecha_fin:
                filtera.append(men)
        else:
            filtera.append(men)

    return filtera
def cuenta_mensajes_por_usuario(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por usuario.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por usuario.
    """
    Dic = {}
    for men in mensajes:
        if Dic.get(men.usuario) != None:
            Dic[men.usuario]=Dic[men.usuario]+1
        else:
            Dic.setdefault(men.usuario,1)

    return Dic
def cuenta_mensajes_por_hora(mensajes: list[Mensaje]) -> dict[int, int]:
    """
    Devuelve un diccionario con el número de mensajes por hora del día (0-23).

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[int, int]: Diccionario con el conteo de mensajes por hora.
    """    
    Dic = {}

    if len(mensajes) == 0:
        return Dic
        
    for i in range(0,25):
        Dic.setdefault(i,0)

    for men in mensajes:
        Dic[men.hora.hour]=Dic[men.hora.hour]+1
    
    return Dic
def cuenta_mensajes_por_dia_semana(mensajes: list[Mensaje]) -> dict[str, int]:
    """
    Devuelve un diccionario con el número de mensajes por día de la semana.
    Las claves deben ser los nombres de los días: Lunes, Martes...

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, int]: Diccionario con el conteo de mensajes por día de la semana.
    """
    Dic = {}
   
    if len(mensajes) == 0:
       return Dic
           
    for i in DIAS_SEMANA:
       Dic.setdefault(i,0)

    for men in mensajes:
        dia = DIAS_SEMANA[men.fecha.weekday()]
        Dic[dia] = Dic[dia]+1
    return Dic
def calcula_longitud_media_por_usuario(mensajes: list[Mensaje]) -> dict[str, float]:
    """
    Devuelve un diccionario con la longitud media de los mensajes por usuario.

    Parámetros: 
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    dict[str, float]: Diccionario con la longitud media de los mensajes por usuario.
    """
    Dic = {}
    res = {}
    if len(mensajes) == 0:
        return res
    for men in mensajes:
        if Dic.get(men.usuario) != None:
            Dic[men.usuario][1]= Dic[men.usuario][1] + len(men.texto)
            Dic[men.usuario][0]= Dic[men.usuario][0] + 1
        else:
            Dic.setdefault(men.usuario,[1,len(men.texto)])

    for (user,lista) in Dic.items():
        res.setdefault(user,lista[1]/lista[0])

    return res
def detecta_dia_mas_activo(mensajes: list[Mensaje]) -> tuple[date, int]|None:
    """Devuelve una tupla (fecha, numero_mensajes) del día con más actividad.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.

    Devuelve:
    tuple[date, int]|None: Tupla con la fecha y el número de mensajes, o None si no hay mensajes.
    """
    Dic = {}
    if len(mensajes) == 0:
        return None
    
    for men in mensajes:
        if Dic.get(men.fecha) != None:
            Dic[men.fecha]=Dic[men.fecha]+1
        else:
            Dic.setdefault(men.fecha,1)

    max_num = None
    max_elm = None
    for (elem,numero) in Dic.items():
        if max_num == None or max_num < numero:
            max_elm = elem
            max_num = numero
    return (max_elm,max_num)

def analiza_palabras_caracteristicas(mensajes: list[Mensaje], usuario: str, n: int = 100) -> list[tuple[str, int]]:
    """
    Devuelve una lista de tuplas (palabra, recuento) con las n palabras más características de un usuario.
    Los recuentos se calculan sumando las apariciones de las palabras en mensajes del usuario y restando las 
    apariciones de esas palabras en mensajes de otros usuarios.

    Parámetros:
    mensajes (list[Mensaje]): Lista de mensajes.
    usuario (str): Nombre del usuario a analizar.
    n (int): Número de palabras más características a devolver.

    Devuelve:
    list[tuple[str, int]]: Lista de n tuplas (palabra, recuento) ordenadas por recuento descendente.
    """
    res = []
    texto_de_usuario = ""
    for men in mensajes:
        if men.usuario == usuario:
            texto_de_usuario+=(" "+men.texto)

    palabras = texto_de_usuario.split()
    Dic = {}
    for men in palabras:
        numero = texto_de_usuario.count(men)
        if Dic.get(men) != None:
            continue
        else:
            Dic.setdefault(men,numero)

    res = list(Dic.items())
    return res
