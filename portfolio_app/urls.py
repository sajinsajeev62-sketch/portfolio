from django.urls import path
from . import views
from .views import main

urlpatterns = [
    path('',views.main, name='main'),
]