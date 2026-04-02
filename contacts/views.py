from django.shortcuts import render
from django.http import HttpResponse

def contact(request):
    if request.method == 'POST': 
        return HttpResponse('<h1>IT WORKS</h1>') 
