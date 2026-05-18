from multiprocessing import context
from django.shortcuts import render
from datetime import datetime

# Create your views here.
class User:
    def __init__(self, name,age):
        self.name = name
        self.age = age

    def home(request):
        context = {
            'name' : 'Saad Ali',
            'age' : 28,
            'date' : datetime.now(),
            'skills' : ['python', 'django', 'flask'],
            'user' : User('Saad',26),
            'blog' : {
                'title' : 'Django Template Intro',
                'author' : {
                    'name' : 'Saad',
                    'age' : 28
                },
                'content' : '<b>This Is Bold</b>',
                'created_at' : datetime(2026,2,28,20,35)
            },
            'empty_value' : None,
        }

        return render(request, 'home.html',context)