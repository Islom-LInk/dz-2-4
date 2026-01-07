from django.contrib import admin 
from calendar import c
from apps.aman.models import Settinges
# Register your models here.

admin.site.register(Settinges)

# @admin.register(Settinges)
# class Settingesadmin(admin.modeldmin):
#     list_desplay = []