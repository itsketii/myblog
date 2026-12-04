from django.urls import path
from .views.home import home


rlpatterns = [
    path('', home, name='home'),

]