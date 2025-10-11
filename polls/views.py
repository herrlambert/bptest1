from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Guten Tag. Du bist bei Polls Index, ja!")
'''
def detail(request, question_id):
    return HttpResponse(f"Du schaust auf die Frage {question_id}.")
'''
def detail(request, question_id):
    return HttpResponse("You're looking at question %s." % question_id)

def results(request, question_id):
    response = f"Du schaust auf die Ergebnisse der Frage {question_id}."
    return HttpResponse(response)

def vote(request, question_id):
    return HttpResponse(f"Du stimmst für die Frage {question_id}.")


