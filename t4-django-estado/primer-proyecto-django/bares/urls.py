from django.urls import path

from . import views

urlpatterns = [
path("buscar/", views.buscar, name="buscar"),
path("", views.listado, name="listado"),
path("<int:pk>/", views.detalle, name="detalle"),
path("<int:pk>/plato/",views.plato,name="plato"),
path("sugerir/", views.sugerir, name="sugerir"),
path("sugerir/gracias/", views.sugerencia_enviada, name="sugerencia_enviada"),
path("barrio/", views.elegir_barrio, name="elegir_barrio"),
]