from django.urls import path
from .views import *

urlpatterns=[
    path('alltracks/' , alltracks , name = "alltracks" ),
    path('track/' , gettrackbyid),
    path('update/<int:id>/' , updatetrack , name = "updatetrack"),
    path('insert/' , insertrack , name = "inserttrack"),
    path('delete/' , deletetrack)
]