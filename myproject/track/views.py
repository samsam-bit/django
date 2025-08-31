from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
 
def alltracks(request):
    tracks=[[1 , 'django'] , [2 ,'flask'] , [3 , 'python']]
    return render(request , 'track/list.html' , context ={'tracks' : tracks})

def gettrackbyid(request):
    return HttpResponse('<h1> WHATEVER </h1>')

def updatetrack(request , id):
    return HttpResponse(f'<h1> welcome to update {id} </h1>')

def insertrack(request):
     return render(request , 'track/insert.html')

def deletetrack(request):
    return HttpResponse('<h1> welcome to delete </h1> ')
