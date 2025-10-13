from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Question

'''
def index(request):
    return HttpResponse("Guten Tag. Du bist bei Polls Index, ja!")
'''
def index(request):
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    template = loader.get_template("polls/index.html")
    context = {"latest_question_list": latest_question_list}
    return HttpResponse(template.render(context, request))

def detail(request, question_id):
    return HttpResponse(f"Du schaust auf die Frage {question_id}.")

def results(request, question_id):
    response = f"Du schaust auf die Ergebnisse der Frage {question_id}."
    return HttpResponse(response)

def vote(request, question_id):
    return HttpResponse(f"Du stimmst für die Frage {question_id}.")


