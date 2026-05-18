from email import message
from zipapp import create_archive
from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=50)
    message = models.TextField()
    created_at = models.DateField(auto_now_add=True) 

    def __str__(self) -> str:
        return str(self.name)