from django.urls import path
from . import views

urlpatterns = [
    path("add/", views.add_anime, name="add_anime"),
]
