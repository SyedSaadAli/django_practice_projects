from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'shop/home.html')

def shop(request):
    return render(request, 'shop/shop.html')