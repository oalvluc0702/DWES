from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape
from . import datos

# Create your views here.
def portada(request):
    contexto = {"bares": datos.listar_bares(),
                "contador": datos.bares_por_barrio_contador()}
    return render(request,"bares/portada.html",contexto)

def listado(request):
    contexto = {"bares": datos.listar_bares()}
    return render(request, "bares/listado.html", contexto)


def acerca(request):
    return HttpResponse('<p> Esta página van sobre los bares de tapeo en Cádiz escrita por Óscar Álvarez Lucas y hecha con django </p>')

def inspector(request):
    return HttpResponse(f"method {request.method}\n"
                        f"path: {request.path}\n"
                        f"GET: {dict(request.GET)}\n"
                        f"navegador: {request.headers.get('User-Agent','desconocido')}\n"
                        f"meta: {request.META.get('REMOTE_ADDR', 'desconocido')}"
                        f"host: {request.headers.get('Host','desconocido')}",
                        content_type= "text/plain; charset = utf-8",

    )
def sugerir(request):
    valores = {"nombre": "", "barrio": "", "precio": "", "comentario": ""}
    errores = []
    resumen = None

    if request.method == "POST":
        valores["nombre"] = request.POST.get("nombre", "").strip()
        valores["barrio"] = request.POST.get("barrio", "").strip()
        valores["precio"] = request.POST.get("precio", "").strip()
        valores["comentario"] = request.POST.get("comentario", "").strip()

        errores = datos.validar_sugerencia(valores)

        if not errores:
            resumen = {
                "nombre": valores["nombre"],
                "barrio": valores["barrio"],
                "precio": float(valores["precio"].replace(",", ".")),
            }

    contexto = {
        "valores": valores,
        "errores": errores,
        "resumen": resumen,
        "barrios": datos.listar_barrios(),
    }
    return render(request, "bares/sugerir.html", contexto)

def buscar(request):
    termino = request.GET.get("q","").strip()
    barrio = request.GET.get("barrio","").strip()
    resultados = datos.buscar_bares(termino,barrio)

    if termino and barrio:
        descripcion = f"{termino} en {barrio}"
    elif termino:
        descripcion = f"{termino}"
    elif barrio:
        descripcion = f"{barrio}"
    else:
        descripcion = f"toda la guía"
    
    contexto = {
        "q": termino,
        "resultados": resultados,
        "barrio": barrio,
        "barrios":datos.listar_barrios(),
        "descripcion": descripcion,
    }
    return render(request,"bares/buscar.html",contexto)
    
def detalle(request, pk: int):
    bar = datos.obtener_bar(pk)
    if bar is None:
        
        return HttpResponseNotFound("<h1> No se ha encontrado ningún bar </h1>")
    contexto = {"bar":bar,
                "otros":datos.bares_por_barrio(bar["barrio"])}
    return render(request,"bares/detalle.html",contexto)


def plato(request, pk):
    bar = datos.obtener_bar(pk)
    if bar is None:
        
        return HttpResponseNotFound("<h1> No se ha encontrado ningún bar </h1>")

    return render(request,"bares/plato.html",{"bar":bar})