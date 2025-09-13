from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Guten Tag. Du bist bei Polls Index, ja!")

