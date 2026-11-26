from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(GradeLevel)
class GradeLevelAdmin(admin.ModelAdmin):
    pass

@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    pass

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'school_class', 'gender', 'birth_date']
    list_filter = ['school_class', 'gender', 'birth_date']

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    pass

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    pass

@admin.register(TeachingAssignment)
class TeachingAssignmentAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'subject']
    list_filter = ['teacher', 'subject']