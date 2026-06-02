from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_list, name='user_list'),
    path('new/', views.user_create, name='user_create'),
    path('<str:user_id>/edit/', views.user_edit, name='user_edit'),
    path('<str:user_id>/delete/', views.user_delete, name='user_delete'),
]
