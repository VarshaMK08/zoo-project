"""
URL configuration for zoo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.display_home, name='home'),
    path('tiger/',views.display_tiger,name="tiger"),
    path('elephant/',views.display_elephant,name="Elephant"),
    path('rhinos/',views.display_rhino,name="Rhinos"),
    path('dog/',views.display_dog,name="dog"),
    path('leopard/',views.display_leopard,name="leopard"),
    path('lion/',views.display_lion,name="lion"),
    path('peacock/',views.display_peacock,name="peacock"),
    path('monkey/',views.display_monkey,name="monkey"),
    path('snakes/',views.display_snakes,name="snakes"),
    path('horse/',views.display_horse,name="horse"),

    path('animals/',views.animal_data,name='Animal Data'),
    path('zoo/',views.zoo_data,name='Zoo Data'),

    path('login/',views.login,name='login point'),

    path('dashboard/',views.dashboard)


]


