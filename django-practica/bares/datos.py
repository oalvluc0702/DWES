import json
from pathlib import Path
import unicodedata
# Import de fichero
RUTA_DATOS = Path(__file__).parent / "bares.json"

with RUTA_DATOS.open(encoding = "utf-8") as fichero:
    BARES = json.load(fichero)


def validar_sugerencia(valores):
    """Devuelve la lista de errores de una sugerencia; vacía si es válida."""
    errores = []

    if valores["nombre"] == "":
        errores.append("Escribe el nombre del bar.")

    if valores["barrio"] not in BARRIOS:
        errores.append("Elige un barrio de la lista.")

    try:
        precio = float(valores["precio"].replace(",", "."))
    except ValueError:
        precio = None
    if precio is None or not 1 <= precio <= 100:
        errores.append("El precio medio debe ser un número entre 1 y 100.")

    return errores

def listar_barrios():
    """Barrios sin repetir, ordenados."""
    return sorted({bar["barrio"] for bar in BARES})
<<<<<<< HEAD
=======

>>>>>>> 597906b8282e5b2d6be3d4989265f508b0dd82c4
BARRIOS = listar_barrios()

def normalizador(texto: str) -> str:
    descompuesto = unicodedata.normalize("NFD", texto.casefold())
    return "".join(c for c in descompuesto if unicodedata.category(c) != "Mn")

def bares_por_barrio_contador():
    contador = {}
    for bar in BARES:
        barrio = bar.get("barrio")
        contador[barrio] = contador.get(barrio,0) +1
    return contador

def listar_bares() -> list[dict]:
    return BARES

def obtener_bar(identificador: int) -> dict | None:
    """ Devuelve el bar con ese identificar, o None si no existe"""
    for bar in BARES:
        if bar["id"] == identificador:
            return bar
    return None
def buscar_bares(termino: str = "", barrio: str = "") -> list[dict]:
    """ Devuelve los bares cuyo nombre contiene el término
    La Comparación ignora mayúsculas, minúsculas y tildes
    """
    lista_bares = []
    termino = normalizador(termino)
    barrio = normalizador(barrio)
    for bar in BARES:
        if barrio and normalizador(bar["barrio"]) != barrio:
            continue
        if termino and not (termino in normalizador(bar["nombre"]) or
                            termino in normalizador(bar["especialidad"])):
            continue
        lista_bares.append(bar)
    
    return lista_bares

def bares_por_barrio(barrio: str) -> list[dict]:
    barrio = normalizador(barrio)
    lista_bares = []
    for bar in BARES:
        if normalizador(bar["barrio"]) == barrio:
            lista_bares.append(bar)
    return lista_bares
