from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    add=models.CharField(max_length=30)
    dept=models.CharField(max_length=15)
    sal=models.FloatField()