from django.contrib import admin
from django.urls import path

from Bus.views import home_search

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_search, name='home'),
]
