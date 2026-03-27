from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from projects import views as projects_views

urlpatterns = [
    path('reports/', projects_views.reports, name='reports'),
    path('reports/download_pdf/', projects_views.download_report_pdf, name='download_report_pdf'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
