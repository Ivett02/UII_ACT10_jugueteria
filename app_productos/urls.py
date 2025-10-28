from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:id>/', views.view_producto, name='view_producto'),
    path('add/', views.add_producto, name='add_producto'),
    path('edit/<int:id>/', views.edit_producto, name='edit_producto'),
    path('delete/<int:id>/', views.delete_producto, name='delete_producto'),
]
