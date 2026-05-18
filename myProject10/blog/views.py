from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'base.html')

def blog(request):
    students_list = [
        {"name": "Saad", "class":"10th"},
        {"name": "Ebad", "class":"9th"},
        {"name": "Dilawar", "class":"10th"},
        {"name": "Ammad", "class":"8th"},
    ]
    return render(request, 'blog.html', {'students': students_list})