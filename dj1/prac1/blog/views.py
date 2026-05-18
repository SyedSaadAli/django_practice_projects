import http
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the blog home page")

def about(request):
    a = 10 + 60
    return HttpResponse(f"Welcome to the About Us page {a}")

def services(request):
    return HttpResponse("Welcome to the Services page")

def contact(request):
    return HttpResponse("Welcome to the contact Us page")