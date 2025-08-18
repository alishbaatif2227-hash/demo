# from django.shortcuts import render

# Create your views here.

# from django.http import HttpResponse


# def index(request):
#     return HttpResponse("Hello, My name is Alishba.")

from django.shortcuts import render

def index(request):
    return render(request, 'index.html')