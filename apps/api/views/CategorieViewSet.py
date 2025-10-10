from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from apps.api.serializers.CategorieSerializer import *
from rest_framework import viewsets



class CategorieViewSet(viewsets.ModelViewSet):

    queryset = Categorie.objects.all().order_by('-id')
    serializer_class = CategorieSerializer
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]