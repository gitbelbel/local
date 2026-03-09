from django.urls import path
from . import views

urlpatterns = [
    path('nd/', views.nd, name='nd'),
]