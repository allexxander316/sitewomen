from django.http import HttpResponse
from django.shortcuts import render

def index(request): # HttpRequest
    return HttpResponse('<h4>Страница приложения women.</h4>')

def categories(request): # HttpRequest
    return HttpResponse('<h2>Страница приложения cat.</h2>')
