"""
URL configuration for template project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

BASE_API_URL = "api/"


urlpatterns = [
    path('admin/', admin.site.urls),
    path(f"{BASE_API_URL}schema", SpectacularAPIView.as_view(), name="schema"),
    path(f"{BASE_API_URL}docs", SpectacularSwaggerView.as_view(url_name="schema")),
    path(f"{BASE_API_URL}recoc", SpectacularRedocView.as_view(url_name="schema")),

    path(f"{BASE_API_URL}auth/", include("core.urls")),

    path(f"{BASE_API_URL}", include("benefit.urls"))
]
