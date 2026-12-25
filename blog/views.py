from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    name = "Арсен"
    age = 23

    return render(request, 'home.html', {
        'name': name,
        'age': age
    })


def about(request):
    return HttpResponse("О нас")


def contacts(request):
    return HttpResponse("Наши контакты")
