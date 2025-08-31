from django.urls import path
from .views import *

urlpatterns=[
    path('alltrainees/' , alltrainees , name = "alltrainees" ),
    path('track/' , gettrackbyid),
    path('update/<int:id>/' , updatetrainee , name = "updatetrainee"),
    path('insert/' , inserttrainee , name = "inserttrainee"),
    path('delete/' , deletetrainee)
]