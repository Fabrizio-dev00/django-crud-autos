from django.urls import path
from .views import AutoListView, AutoCreateView, AutoDeleteView, AutoUpdateView

urlpatterns = [
    path('', AutoListView.as_view(), name='auto_list'),
    path('crear/', AutoCreateView.as_view(), name='auto_crear'),
    path('editar/<int:pk>/', AutoUpdateView.as_view(), name='auto_editar'),
    path('eliminar/<int:pk>/', AutoDeleteView.as_view(), name='auto_eliminar'),
]