from django.urls import path
from .views import hello, register, profile, create_profile, update_profile, weather

urlpatterns = [
    path('hello/', hello),
    path('register/', register),
    path('profile/', profile),
    path('create-profile/', create_profile),
    path('update-profile/', update_profile),
    path('weather/', weather),
]