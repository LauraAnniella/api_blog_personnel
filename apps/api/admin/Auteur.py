from django.contrib import admin
from apps.api.models.main import Auteur

class AdminAuteur(admin.ModelAdmin):
    list_display = ('prenom', 'nom', 'email')  # champs existants

admin.site.register(Auteur, AdminAuteur),

