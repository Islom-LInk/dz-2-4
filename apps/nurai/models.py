from django.db import models

# Create your models here.

class Settinges(models.Model):
    tetli = models.CharField(max_length=255)
    isss = models.TextField()