from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display=('name', 'age', 'cls', 'city')
    search_fields=('name', 'age', 'city')
    list_filter=('age', 'cls')
    ordering=('name', 'age',)