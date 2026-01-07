from django.db import models

# Create your models here.
class Settinges(models.Model):
    # tli = models.CharField( max_length=255 verbos_name = "названия сайти")
    issss = models.TextField(verbose_name = "описания")

    class meta:
        verbose_name = "настройка сайта"
        verbose_name = "настройка сайта"