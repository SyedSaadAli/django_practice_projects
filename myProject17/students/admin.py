from re import search
from django.contrib import admin
from students.models import Student

# Register your models here.
# admin.site.register(Student)
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'city')
    search_field = ('name', 'city')
    list_filter = ('age', 'city')
    ordering = ('name',)