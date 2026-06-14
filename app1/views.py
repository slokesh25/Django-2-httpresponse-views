from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def lokesh(request):
    return HttpResponse('<h1> LOKESH is the Best Enterpreneur</h1>')

def risha(request):
    return HttpResponse('<h1> RISHA is My Bussiness Partner </h1>')
