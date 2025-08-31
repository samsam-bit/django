from django.shortcuts import render
from django.http import HttpResponse
from .models import Trainee

# Create your views here.
def alltrainees(request):
    # trainees=[[1 , 'Fawzy'] , [2 ,'Manny'] , [3 , 'Lenore']]
    context = {}
    context['trainees'] = Trainee.objects.all()
    return render(request , 'trainee/list.html' , context)

def gettrackbyid(request):
    return HttpResponse('<h1> WHATEVER </h1>')

def updatetrainee(request , id):
    return HttpResponse(f'<h1> welcome to update {id} </h1>')

def inserttrainee(request):
    if request.method == 'POST':
        name = request.POST.get('trname')
        email = request.POST.get('tremail')
        image = request.FILES.get('trimage')
        Trainee.objects.create(name=name , email=email , image=image)
        return render(request , 'trainee/insert.html' )

    return render(request , 'trainee/insert.html')
   

def deletetrainee(request):
    return HttpResponse('<h1> welcome to delete </h1> ')
