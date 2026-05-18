from email.policy import default
from enum import unique
from django.db import models

# Create your models here.
class Students(models.Model):
    name = models.CharField( max_length=100)
    age = models.IntegerField()
    email = models.EmailField( max_length=254, unique=True)
    city = models.CharField(max_length=100, default="Unknown")

    def __str__(self) -> str:
        return self.name