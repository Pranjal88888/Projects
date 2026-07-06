from django.db import models

class List(models.Model):
    anime_name=models.CharField(max_length=100)
    character_name=models.CharField(max_length=100)
    total_ep=models.IntegerField()

    def __str__(self):
        return self.anime_name