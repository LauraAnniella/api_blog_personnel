

from django.contrib import admin
from django.urls import path, re_path, include
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from apps.account.views import home

urlpatterns = [
    path('adminPro/', admin.site.urls),
    re_path(r'^$',home),
    path('api/', include("apps.api.urls")),
    path('api/account', include("apps.account.urls")),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),    
    
    # re_path("^(?!media)(?!admin)(?!api)(?!static).*$", TemplateView.as_view(template_name='account/index.html')),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
urlpatterns += staticfiles_urlpatterns()