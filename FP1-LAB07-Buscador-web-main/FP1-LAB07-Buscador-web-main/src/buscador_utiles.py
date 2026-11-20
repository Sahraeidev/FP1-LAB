from collections import Counter

# Conjunto con palabras huecas (se ignoran en las búsquedas, no se indexan)
STOP_WORDS = {'de', 'la', 'que', 'el', 'en', 'y', 'a', 'los', 'del', 'se', 'las', 'por', 'un', 'para', 'con', 'no', 'una', 'su', 'al', 'lo', 'como', 'más', 'pero', 'sus', 'le', 'ya', 'o'}

# Caracteres de puntuación
PUNTUACION = '!¡"#$%&\'()*+,-./:;<=>?¿@[\\]^_`{|}~'

def normalizar_texto(texto: str) -> list[str]:
    res = ""
    res = texto.lower()

    for i in res:
        if i in PUNTUACION or i in "1234567890":
            res = res.replace(i,"")
    res_list = res.split()
    normalizados = []
    for i in res_list:
        if i not in STOP_WORDS:
            normalizados.append(i)

    return normalizados

def procesar_url_en_indice(url: str, texto: str, indice: dict[str, set[str]]):
    lista_de_palabras = normalizar_texto(texto)

    for palabra in lista_de_palabras:
        if palabra in indice:
            indice[palabra].add(url)
        else:
            urls = set()
            urls.add(url)
            indice[palabra] = urls

def buscar_palabra_simple(palabra: str, indice: dict[str, set[str]]) -> set[str]:
    if palabra in indice.keys():
        lista_de_url = set(indice.get(palabra))
        return lista_de_url
    else:
        return set()

def buscar_palabras_or(frase: str, indice: dict[str, set[str]]) -> set[str]:
    res = set()
    palabras = normalizar_texto(frase)
    if len(palabras) == 0 :
        return set()

    for i in palabras:
        if i in indice.keys():
            res = res | indice[i]

    return res

def buscar_palabras_and(frase: str, indice: dict[str, set[str]]) -> set[str]:
    res = set()
    palabras = normalizar_texto(frase)
    if len(palabras) == 0 :
        return set()
    
    for i in palabras:
        if i in indice.keys():
            res = res | indice[i]
    
    for i in palabras:
            if i in indice.keys():
                res = res & indice[i]
            else:
                return set()
    return res

def procesar_url_en_indice_top_n(url: str, texto: str, indice: dict[str, set[str]], top_n: int=1000):
    palabras = normalizar_texto(texto)
    counter = Counter(palabras)
    i = 1
    for item in counter:
        if i > top_n:
            break
        if item in indice:
            indice[item].add(url)
        else:
            urls = set()
            urls.add(url)
            indice[item] = urls
        i+=1 
    print("asfasf")
        
def calcula_estadisticas_indice(indice: dict[str, set[str]]) -> tuple[int, int, float]:
    
    numero_de_palabras = len(indice.keys())
    numero_de_urls = 0
    numero_de_urls_distintas = 0
    urls = set()
    for elemento in indice.values():
        urls = urls | elemento
        numero_de_urls_distintas+=len(elemento)
    numero_de_urls = len(urls)

    if numero_de_palabras != 0:
        promedio = numero_de_urls_distintas / numero_de_palabras
    else:
        promedio = 0.0
    return (numero_de_palabras, numero_de_urls, promedio)    
