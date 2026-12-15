from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest, HttpResponseNotFound, Http404, HttpResponseNotAllowed
from django.utils.html import escape

from . import datos
# Create your views here.

def leer_visitas(request):
    try:
        visitas = request.COOKIES.get("visitas","0")
        visitas = int(visitas)
    except ValueError:
        visitas = 0

    if visitas < 0:
        visitas = 0
    return visitas

def detalle(request: HttpRequest, pk: int):
    
    bar = datos.obtener_bar(pk)
    if bar is None:
        raise Http404("No hay ningún bar con ese identificador.")
    favoritos = request.session.get("favoritos",[])
    otros_barrios = datos.bares_por_barrio(bar["barrio"])
    contexto = {"bar": bar,
                "otrosBares": otros_barrios,                                  "es_favorito": pk in favoritos}
                
    return render(request, "bares/detalle.html", contexto )
    
def alternar_favorito(request:  HttpRequest,pk: int):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    
    if datos.obtener_bar(pk) is None:
        raise Http404("No hay ningún bar con ese identificador.")

    favoritos = request.session.get("favoritos",[])

    if pk in favoritos:
        favoritos.remove(pk)
    else:
        favoritos.append(pk)

    request.session["favoritos"] = favoritos
    return redirect("detalle", pk=pk)

def favoritos(request):
    bares = []
    for identificador in request.session.get("favoritos", []):
        bar = datos.obtener_bar(identificador)
        if bar is not None:
            bares.append(bar)
    return render(request, "bares/favoritos.html", {"bares": bares})

def portada(request: HttpRequest):
    """ al principio los bares viajan escapados y con el safe"""
    barrio = request.COOKIES.get("barrio","")

    if barrio not in datos.BARRIOS:
            #la cookie viene del cliente: puede faltar o traer cualquier cosa.
            barrio = ""
    
    visitas = leer_visitas(request) + 1

    contexto = {"bares": datos.listar_bares(),
                "barrios":datos.BARRIOS,
                "barrio": barrio,
                "bares_barrio":datos.bares_por_barrio(barrio),
                "visitas": visitas}
    respuesta = render(request,"bares/portada.html",contexto)

    respuesta.set_cookie("visitas",str(visitas),max_age=datos.UN_MES, httponly=True,samesite="Lax")

    return respuesta



def listado(request):
    """ Cuando no tiene el safe los caracteres no se escapan por lo cual es como si estuvieran con los caracteres tal cual los metes y el navegador los interpreta como etiquetas si fuera el caso, y cuando pones el safe los caracteres llegan escapados, por lo cual ya no contarían por ejemplo como etiquetas""" 
    contexto = {"bares":datos.listar_bares()}
    return render(request, "bares/listado.html", contexto)


def inspector(request : HttpRequest):
    """ aparece mi IP de localhost porque es desde donde estoy realizando la petición y el host es localhost:8000 porque es hacia donde estoy realizando la petición """
    return HttpResponse(
        
        f"method: {request.method}\n"
        
        f"path:   {request.path}\n"
        
        f"GET:    {dict(request.GET)}\n"
        
        f"REMOTE_ADDR: {request.META['REMOTE_ADDR']}\n"

        f"Host: {request.headers.get('Host','desconocido')}\n",
        
        content_type="text/plain; charset=utf-8",
    
    )

def buscar(request):
    
    #valores: list[str]= request.GET.getlist("q")
    
    #termino = valores[0].casefold() if valores else ""
    
    barrios = datos.listar_barrios()
    termino = request.GET.get("q","").strip()
    barrio = request.GET.get("barrio","").strip()
    if termino:
        resultados = datos.buscar_bares(termino,barrio)
    else:
        resultados = datos.listar_bares()

    contexto = {"resultados": resultados,
                "q": termino,
                "barrios": barrios}

    """  
    return HttpResponse(
        
        "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
    
    ) """
    return render(request, "bares/buscar.html", contexto)
    #aviso = datos.generar_aviso(valores)
    
    #return HttpResponse(f"{aviso}<p>Buscando «{escape(termino)}»...</p>")

def plato(request: HttpRequest, pk: int):
    """Solo recibe un único argumento que es el id, no puede recibir más, y plato/ aporta solo la dirección para que se ejecute la vista."""
    for bar in datos.BARES:
        
        if bar["id"] == pk:
                
            return HttpResponse(
                    
            f"<h1>{bar['nombre']}</h1><p>Barrio: {bar['barrio']}</p>"
            f"<p> El plato estrella del bar {bar['id']} es : {bar['especialidad']}"
            )
    
    return HttpResponseNotFound("No hay ningún bar con ese identificador.")
def sugerir(request):
    
    valores = {"nombre": "", "barrio": "", "precio": "", "comentario": ""}
    
    errores = []
    
    resumen = None

    
    if request.method == "POST":
        
        valores["nombre"] = request.POST.get("nombre", "").strip()
        
        valores["barrio"] = request.POST.get("barrio", "").strip()
        
        valores["precio"] = request.POST.get("precio", "").strip()
        
        valores["comentario"] = request.POST.get("comentario", "").strip()

        
        errores = validar_sugerencia(valores)

        
        if not errores:
            request.session["ultima_sugerencia"] = valores["nombre"]
            return redirect("sugerencia_enviada")
            


    
    contexto = {
        
        "valores": valores,
                
        "errores": errores,
                
        "resumen": resumen,
                
        "barrios": datos.BARRIOS,
    
}
    
    return render(request, "bares/sugerir.html", contexto)
def validar_sugerencia(valores):
    """Devuelve la lista de errores de una sugerencia; 
        vacía si es válida."""
    
    errores = []

    
    if valores["nombre"] == "":
        
        errores.append("Escribe el nombre del bar.")

    
    if valores["barrio"] not in datos.BARRIOS:
        
        errores.append("Elige un barrio de la lista.")

    
    try:
        
        precio = float(valores["precio"].replace(",", "."))
    
    except ValueError:
        
        precio = None
    
    if precio is None or not 1 <= precio <= 100:
        
        errores.append("El precio medio debe ser un número entre 1 y 100.")

    
    return errores
def sugerencia_enviada(request: HttpRequest):
    contexto = {"nombre": request.session.get("ultima_sugerencia","")}
    return render(request, "bares/sugerencia_enviada.html", contexto)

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

def vaciar_favoritos(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    try:
        clave = int(request.POST.get("clave", ""))
    except ValueError:
        return redirect("favoritos")

    favs = request.session.get("favoritos", [])

    if clave in favs:
        favs.remove(clave)
        request.session["favoritos"] = favs

    return redirect("favoritos")
    