from django.shortcuts import render

from django.http import HttpResponse
from .db import anime_collection

def add_anime(request):
    
    anime = {
        "name":"One Piece",
        "episodes": 500,
        "rating":9.9,
    }
    anime_collection.insert_one(anime)

    return HttpResponse("Anime Added")

