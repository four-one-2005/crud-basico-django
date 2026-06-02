from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('new/', views.movie_create, name='movie_create'),
    path('<str:movie_id>/', views.movie_detail, name='movie_detail'),
    path('<str:movie_id>/edit/', views.movie_edit, name='movie_edit'),
    path('<str:movie_id>/delete/', views.movie_delete, name='movie_delete'),
]
