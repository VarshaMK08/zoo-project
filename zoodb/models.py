
from django.db import models

class Animal(models.Model):
    name = models.CharField(max_length=10,primary_key=True)
    age = models.CharField(max_length=10)
    food = models.CharField(max_length=10)
    place = models.CharField(max_length=15)

class Donar(models.Model):
    name = models.CharField(max_length=10)
    place = models.CharField(max_length=10)
    animal = models.CharField(max_length=10)
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=10)


class CareTaker(models.Model):
    name = models.CharField(max_length=10)
    Id = models.CharField(max_length=10,primary_key=True)
    rating = models.FloatField()
    animal = models.CharField(max_length=10)
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=10)