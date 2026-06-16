from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

def metrics_view(request):
    """Собственный обработчик для метрик Prometheus"""
    return HttpResponse(generate_latest(), content_type=CONTENT_TYPE_LATEST)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accesssecurity.urls')),
    path('metrics/', metrics_view),  # ← собственный обработчик
]