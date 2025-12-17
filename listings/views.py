from django.shortcuts import render, get_object_or_404
from .models import Property

def home(request):
    properties = Property.objects.all()
    return render(request, 'listings/home.html', {
        'properties': properties
    })

def property_detail(request, pk):
    property = get_object_or_404(Property, pk=pk)
    return render(request, 'listings/detail.html', {
        'property': property
    })

 #Create your views here.
