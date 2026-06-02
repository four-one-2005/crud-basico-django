from django.urls import path
from . import views

urlpatterns = [
    path('', views.theater_list, name='theater_list'),
    path('new/', views.theater_create, name='theater_create'),
    path('<str:theater_id>/edit/', views.theater_edit, name='theater_edit'),
    path('<str:theater_id>/delete/', views.theater_delete, name='theater_delete'),
]
