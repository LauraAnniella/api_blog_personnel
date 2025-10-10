from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from apps.api.serializers.AuteurSerializer import *
from rest_framework import viewsets



class AuteurViewSet(viewsets.ModelViewSet):
    queryset = Auteur.objects.all()
    serializer_class = AuteurSerializer
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]