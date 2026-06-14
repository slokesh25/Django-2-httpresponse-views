from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def vinoth(request):
    return HttpResponse('<h1> vinoth is good boy</h1>')

def sandhya(request):
    return HttpResponse('<h1> sandhya is best akka for vinoth</h1>')
