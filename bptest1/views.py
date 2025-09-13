from django.http import HttpResponse
from django.template import loader

def hello(request):
    template = loader.get_template('versuch.html')
    return HttpResponse(template.render())
