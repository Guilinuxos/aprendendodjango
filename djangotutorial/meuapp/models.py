from django.db import models

# Create your models here.
class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    editora = models.CharField(max_length=40)
    ano = models.IntegerField()
    genero = models.CharField(max_length=40)
    status = models.BooleanField(default=True)
    

    def __str__(self):
        return f"{self.titulo}|{self.autor}|{self.editora}|{self.ano}|{self.genero}|{self.status}"


    

