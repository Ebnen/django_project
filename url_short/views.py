from django.shortcuts import render
from django.http import JsonResponse, HttpResponse


def home(request):
    data = { "message": "Welcome to the URL Shortener Home Page!" }
    return JsonResponse(data)