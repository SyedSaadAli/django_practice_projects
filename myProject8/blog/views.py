from django.shortcuts import render
from datetime import datetime

# Create your views here.
def home(request):
    blogs = [
        {"title":"Django Basics", "is_featured":True, "author":"Syed Saad Ali"},
        {"title":"Django Advanced", "is_featured":False, "author":""},
        {"title":"Django REST Frameworks", "is_featured":True, "author":"Jane Doe"}
    ]

    context = {
        "blogs": blogs,
        "today": datetime.now(),
        "html_code": "<h1>Welcome to my curiosity</h1>"
    }
    
    return render(request, 'blog/blog_list.html', context)