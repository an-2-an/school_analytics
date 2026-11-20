from django.urls import path
from .views import *
app_name = 'school_analytics'


urlpatterns = [
    path('', SchoolListView.as_view(), name='index'),
    path('schoolclass/<int:pk>/', SchoolClassDetailView.as_view(), name='school_class_detail'),
    
] 