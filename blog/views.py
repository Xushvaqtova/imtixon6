from django.shortcuts import render, get_object_or_404
from .models import House

def home(request):
    houses = House.objects.all()
    return render(request, 'index.html', {'houses': houses})

# def home(request):
#     houses = House.objects.filter(category_id=1)  # default hovli
#     return render(request, 'home.html', {'houses': houses})

def by_category(request, id):
    houses = House.objects.filter(category_id=id)
    return render(request, 'home.html', {'houses': houses})

def contact(request):
    return render(request, 'contact.html')

def detail(request, id):
    house = get_object_or_404(House, id=id)
    return render(request, 'detail.html', {'house': house})