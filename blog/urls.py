from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<int:id>/', views.by_category, name='by_category'),
    path('contact/', views.contact, name='contact'),
    path('house/<int:id>/', views.detail, name='detail'),
]