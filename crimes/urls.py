from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Crímenes - CRUD
    path('crimenes/',                     views.lista_crimenes,   name='lista_crimenes'),
    path('crimenes/<int:reporte_id>/',    views.detalle_crimen,   name='detalle_crimen'),
    path('crimenes/nuevo/',               views.crear_crimen,     name='crear_crimen'),
    path('crimenes/<int:reporte_id>/editar/',   views.editar_crimen,  name='editar_crimen'),
    path('crimenes/<int:reporte_id>/eliminar/', views.eliminar_crimen, name='eliminar_crimen'),

    # Organización
    path('distritos/', views.lista_distritos, name='lista_distritos'),
    path('areas/',     views.lista_areas,     name='lista_areas'),
]