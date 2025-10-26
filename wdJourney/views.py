from django.shortcuts import render
from .models import Journey

# Create your views here.
def index(request):
    journeys = Journey.objects.all()  # Get all journeys from DB
    return render(request, 'wdJourney/index.html', {'journeys': journeys})

def about_me(request):
    return render(request, 'wdJourney/aboutMe.html')
