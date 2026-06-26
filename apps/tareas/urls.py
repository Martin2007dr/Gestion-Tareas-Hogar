from django import views
from django.urls import path

from apps.tareas.views import TareaCreateView, TareaDeleteView, TareaListView, TareaUpdateView


app_name = 'tareas'
urlpatterns = [
    path('', TareaListView.as_view(), name = 'lista_tareas'),
    path('crear/', TareaCreateView.as_view(), name = 'tarea_crear'),
    path('editar/<int:pk>/', TareaUpdateView.as_view(), name = 'tarea_editar'),
    path('eliminar/<int:pk>/', TareaDeleteView.as_view(), name = 'tarea_eliminar'),    
    path('tareas/', TareaListView.as_view(), name='tarea_list'),
  
]