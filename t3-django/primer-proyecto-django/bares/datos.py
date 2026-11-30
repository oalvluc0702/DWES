import json
from pathlib import Path
"""
DATOS CON LOS QUE VAN A TRABAJAR
"""
RUTA_DATOS = Path(__file__).parent / "bares.json"

with RUTA_DATOS.open(encoding="utf-8") as fichero:
    BARES = json.load(fichero)

def conteo_bares_barrio():
    conteo = {}
    for bar in BARES:
        conteo[bar["barrio"]] = conteo.get(bar["barrio"],0) + 1
    return conteo

def listar_bares() -> list[dict]:
    """Devuelve la lista completa de bares."""
    
    return BARES

def obtener_bar(identificador: int) -> dict | None:
    """Devuelve el bar con ese identificador, o None si no existe."""
    
    for bar in BARES:
        
        if bar["id"] == identificador:
            
            return bar
    
    return None

def buscar_bares(termino: str) -> list[dict]:
    """Devuelve los bares cuyo nombre contiene el término.

        La comparación ignora mayúsculas y minúsculas.
    """
    
    termino = termino.casefold()
    
    resultados = []
    
    for bar in BARES:
        
        if termino in bar["nombre"].casefold():
            
            resultados.append(bar)
    
    return resultados

def generar_aviso(valores: list) -> str:
    if len(valores > 1):
        return "<p>El parámetro q llegó repetido; solo se atiende al primero.</p>"
    return ""
def bares_por_barrio(barrio: str) -> list[dict]:
    lista = []
    for bar in BARES:
        if bar["barrio"].casefold() == barrio.casefold():
            lista.append(bar)
    return lista