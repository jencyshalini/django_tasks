# views.py
from django.shortcuts import render
from django.http import HttpResponse

def employee(request):
    return HttpResponse("Employee")

# urls
from django.urls import path
from . import views

urlpatterns = [
    path('', view=views.home, name='home'),
]
