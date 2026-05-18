from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name="homepage"),
    path('about-us',views.about, name="aboutus"),
    path('our-services',views.services, name="ourservices"),
    path('contact-us',views.contact, name="contactus"),
]