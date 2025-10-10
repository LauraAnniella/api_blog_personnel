from apps.api.models import Categorie
from django.contrib import admin

class AdminCategorie(admin.ModelAdmin):
    list_display = ['name']
admin.site.register(Categorie, AdminCategorie)
