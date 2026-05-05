from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def information_name(request):
    return HttpResponse("Category page")


def information_female(request):
    return HttpResponse("Category page")


def information_email(request):
    return HttpResponse("Category page")


def information_password(request):
    return HttpResponse("Category page")

