
from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Categorie(TimeStampedModel):
    name = models.CharField(max_length=30)

    def __str__(self):
        return self.name
    

class Auteur(TimeStampedModel):
    nom = models.CharField(max_length=100, default='Anonyme')
    prenom = models.CharField(max_length=100, default='inconnue')
    email = models.EmailField(unique=True, default="default@example.com")

    def __str__(self):
        return f"{self.prenom} {self.nom}"



class Article(TimeStampedModel):
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True)
    auteur = models.ForeignKey(Auteur, on_delete=models.PROTECT)

    def __str__(self):
        return self.titre


