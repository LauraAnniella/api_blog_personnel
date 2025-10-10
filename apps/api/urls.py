from rest_framework import routers
from django.urls import include, path 

from apps.api.views import *


router = routers.DefaultRouter()
router.register(r'categorie', CategorieViewSet, basename='categorie')
router.register(r'auteur', AuteurViewSet, basename='auteur')
router.register(r'article', ArticleViewSet, basename='article')



urlpatterns = [
    path('', include(router.urls)),
]