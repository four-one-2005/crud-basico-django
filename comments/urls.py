from django.urls import path
from . import views

urlpatterns = [
    path('', views.comment_list, name='comment_list'),
    path('new/', views.comment_create, name='comment_create'),
    path('<str:comment_id>/edit/', views.comment_edit, name='comment_edit'),
    path('<str:comment_id>/delete/', views.comment_delete, name='comment_delete'),
]
