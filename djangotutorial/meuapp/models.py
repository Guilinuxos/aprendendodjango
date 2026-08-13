from django.db import models

# Create your models here.
class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    editora = models.CharField(max_length=40)
    ano = models.IntegerField(max_length=4)
    genero = models.CharField(max_length=40)
    

