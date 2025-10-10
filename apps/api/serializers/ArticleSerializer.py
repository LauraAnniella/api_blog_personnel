from rest_framework import serializers
from apps.api.models.main import Article



class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = '__all__'  # ou ['id', 'titre', 'contenu', 'auteur', 'categorie']

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['auteur_nom'] = instance.auteur.nom if instance.auteur else None
        data['categorie_name'] = instance.categorie.name if instance.categorie else None
        return data
