from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def categoria(request):
    return HttpResponse("Category page")


def price(request):
    return HttpResponse("Category page")


def product(request):
    return HttpResponse("Category page")