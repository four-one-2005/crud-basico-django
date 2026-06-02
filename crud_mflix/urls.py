from django.contrib import admin
from django.urls import path, include
from movies import views as home_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_views.dashboard, name='home'),
    path('movies/', include('movies.urls')),
    path('comments/', include('comments.urls')),
    path('users/', include('users_app.urls')),
    path('theaters/', include('theaters.urls')),
]
