from django.shortcuts import render
from django.http import HttpResponse
from todo.models import Contact
from django.contrib import messages
def index(request):
    
    # return HttpResponse("Welcome to the Home Page")

    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
    #return HttpResponse("Welcome to the about Page")
def service(request):
    return render(request,'service.html')
    #return HttpResponse("Welcome to the service Page")
def contact(request):
    if(request.method=="POST"):
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        desc = request.POST.get('desc')
        contact = Contact(email=email,username=name,password=password,desc=desc)
        contact.save()
        print(name,email,password,desc)
        messages.success(request, "You Successfully submitted your form")
    return render(request,'contact.html')
    #return HttpResponse("Welcome to the contact Page")


# Create your views here.
