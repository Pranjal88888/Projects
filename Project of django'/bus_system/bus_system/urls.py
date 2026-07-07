from django.contrib import admin
from django.urls import path

from Bus.views import assignment_list, home_search, timetable_search

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_search, name='home'),
    path('assignments/', assignment_list, name='assignments'),
    path('timetable/', timetable_search, name='timetable'),
]
