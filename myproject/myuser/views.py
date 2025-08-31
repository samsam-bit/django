from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def Login(request):
    return HttpResponse('<h1> Hello from Login! </h1>' )
def Logout(request):
    return HttpResponse('<h1> Hello from Log Out</h1>')
def Register(request):
    return HttpResponse('<h1> Hello from Register </h1>')
