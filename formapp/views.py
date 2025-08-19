from django.shortcuts import render,redirect
# from django.http import HttpResponse
from .forms import Contactform,Loginform


# Create your views here.


# def home(request):
#     return HttpResponse("hello")
def contact_view(request):
    if request.method == "POST":
        form = Contactform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact_view')
    else:
        form = Contactform()


        return render(request, 'contact.html', {'form': form})
    
def login_view(request):
    if request.method == "POST":
        form = Loginform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login_view')
    else:
        form = Loginform()

        return render(request,'login.html', {'form': form})
