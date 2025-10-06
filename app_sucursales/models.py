from django.db import models

# Create your models here.
class sucursales(models.Model):
    direccion= models.TextField(max_length=100)
    telefono= models.IntegerField()
    horario= models.FloatField(unique=True)

    def __str__(self):
        return f"{self.telefono}  {self. direccion}"