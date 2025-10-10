from rest_framework import serializers
from apps.api.models.main import Auteur


class AuteurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Auteur
        fields = '__all__'
