from django.contrib import admin
from .models import Animal
from .models import Donar
from .models import CareTaker


# Register your models here.

admin.site.register(Animal)
admin.site.register(Donar)
admin.site.register(CareTaker)