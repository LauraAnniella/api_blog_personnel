from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from apps.api.serializers.ArticleSerializer import *
from rest_framework import viewsets



class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]