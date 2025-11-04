from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index_http(request):
    return HttpResponse("Hello World")

def index(request):
    return render(request, 'pages/index.html')

def project_list(request):
    return HttpResponse("Projects")

def contact(requst):
    return HttpResponse("Contact")