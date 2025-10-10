from django.contrib import admin
from apps.api.models.main import Article

@admin.register(Article)
class AdminArticle(admin.ModelAdmin):
    list_display = ('titre', 'categorie', 'contenu',  'auteur')
