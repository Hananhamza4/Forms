# from django.shortcuts import render,redirect
# # from django.http import HttpResponse
# from .forms import Contactform,Loginform


# # Create your views here.


# # def home(request):
# #     return HttpResponse("hello")
# # def contact_view(request):
# #     if request.method == "POST":
# #         form = Contactform(request.POST)
# #         if form.is_valid():
# #             form.save()
# #             return redirect('contact_view')
# #     else:
# #         form = Contactform()


# #         return render(request, 'contact.html', {'form': form})
    
# # def login_view(request):
# #     if request.method == "POST":
# #         form = Loginform(request.POST)
# #         if form.is_valid():
# #             form.save()
# #             return redirect('login_view')
# #     else:
# #         form = Loginform()

# #         return render(request,'login.html', {'form': form})

# from .models import UserProfile
# from  django.contrib.auth.models import User
# from  django.contrib.auth import authenticate,login


# def signup(request):
#     if request.method == "POST":
#         username = request.POST['username']
#         mobile = request.POST['mobile']
#         email = request.POST['email']
#         password = request.POST['password']


#         if User.objects.filter(email=email).exists():
#             return render(request,'signup.html', {'error_message': 'fullname already exist.'})
        
#         user = User.objects.create_user(email=email, password=password)

#         profile = UserProfile.objects.create(username=username,mobile=mobile)

#         login(request, user)
#         return redirect('userlogin')
    
#     return render(request, 'signup.html')

# def user_login(request):
#     if request.method == 'POST':
#         email = request.POST['email']
#         password = request.POST['password']
#         user = authenticate(email=email, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('home')
#         else:
#             return render(request, 'login.html', {'error message' : 'Invalid username or password'})
#     return render(request,'login.html')
        
# def home(request):
#     return render(request,'home.html')




from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import UserProfile


def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        mobile = request.POST['mobile']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(email=email).exists():
            return render(request, 'signup.html', {'error_message': 'Email already exists.'})

        # Create User (username is required in default User model)
        user = User.objects.create_user(username=username, email=email, password=password)

        # Create UserProfile and link it with user
        UserProfile.objects.create(user=user, mobile=mobile)

        login(request, user)
        return redirect('user_login')

    return render(request, 'signup.html')


def user_login(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        try:
            # Get the username linked to this email
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
        except User.DoesNotExist:
            user = None

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error_message': 'Invalid email or password'})

    return render(request, 'login.html')


def home(request):
    return render(request, 'home.html')
