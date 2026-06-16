from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accesssecurity.urls')),
    path('metrics/', include('django_prometheus.urls')),
]