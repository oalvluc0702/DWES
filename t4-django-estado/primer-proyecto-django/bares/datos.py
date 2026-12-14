import json
from pathlib import Path
"""
DATOS CON LOS QUE VAN A TRABAJAR
si añades más toda la página se actualiza sin meterlo a fuego.
"""
"""
ACTIVIDADES 6
si añades con .append() en el shell algún barrio en el runserver no se verá reflejado porque son diferentes servicios con 
memorias diferentes, por eso luego es importante la persistencia, para que los usuarios vean todos los mismos datos

"""
BARRIOS = ["La Viña", "El Pópulo", "Santa María"]
RUTA_DATOS = Path(__file__).parent / "bares.json"


with RUTA_DATOS.open(encoding="utf-8") as fichero:
    BARES = json.load(fichero)

UN_MES = 60 * 60 * 24 * 30

def conteo_bares_barrio():
    conteo = {}
    for bar in BARES:
        conteo[bar["barrio"]] = conteo.get(bar["barrio"],0) + 1
    return conteo

def listar_bares() -> list[dict]:
    """Devuelve la lista completa de bares."""
    
    return BARES

def listar_barrios() ->list[str]:
    lista = set()
    for bar in BARES:
        lista.add(bar["barrio"].strip())
    return sorted(lista)

def obtener_bar(identificador: int) -> dict | None:
    """Devuelve el bar con ese identificador, o None si no existe."""
    
    for bar in BARES:
        
        if bar["id"] == identificador:
            
            return bar
    
    return None

def buscar_bares(termino: str, barrio : str = None) -> list[dict]:
    """Devuelve los bares cuyo nombre contiene el término.

        La comparación ignora mayúsculas y minúsculas.
    """
    
    termino = normalizar(termino)
    barrio = normalizar(barrio) if barrio else None
    
    resultados = []
    
    for bar in BARES:
        coincide_termino = (termino in normalizar(bar["nombre"])
                            or termino in normalizar(bar["especialidad"]))
        
        coincide_barrio = barrio is None or barrio in normalizar(bar["barrio"])
        if coincide_termino and coincide_barrio:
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
def normalizar(texto:str) -> str:
    """la función normalizar recibe un texto que es un string y devuelve el mismo texto pero normalizado
    uso la funcion str.maketrans que hace una tabla de transformaciones, usado también en idiomas.
    y con esa misma tabla con la función .translate() de los str cambia los caracteres del origen por el destino.
    """
    tabla_reemplazos = str.maketrans("áéíóú","aeiou")
    texto = texto.strip().casefold().translate(tabla_reemplazos)
    return texto

def elegir_barrio(request):
    
    if request.method != "POST":
            
        return HttpResponseNotAllowed(["POST"])

    
    barrio = request.POST.get("barrio", "")
    
    respuesta = redirect("portada")
    
    if barrio in datos.BARRIOS:
            
        respuesta.set_cookie("barrio", barrio, max_age=datos.UN_MES, httponly=True, samesite="Lax")
        
    else:
            
        respuesta.delete_cookie("barrio")
        
    return respuesta
