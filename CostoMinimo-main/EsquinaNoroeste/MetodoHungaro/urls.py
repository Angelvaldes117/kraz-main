from django.urls import path
from . import views

urlpatterns = [
    path('', views.hungaro, name='hungaro'),  # la vista principal con formulario y resultados
    # path('resultado/', views.hungaro_result, name='hungaro_result'),  <- ELIMINAR o COMENTAR
]
