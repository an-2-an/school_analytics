from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    pass

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'school_class', 'gender', 'birth_date']
    list_filter = ['school_class', 'gender', 'birth_date']