from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
# Create your views here.

def home(request):
    return render(request, 'todo/home.html')


    
def signupuser(request):
    if request.method == 'GET': #the first time the page is loaded
        return render(request, 'todo/signupuser.html', {'form':UserCreationForm()})
    else: # The user has already submited the form
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(request.POST['username'], password=request.POST['password1'])
                user.save()
                login(request, user)
                return redirect('currenttodos')
            except IntegrityError:
                return render(request, 'todo/signupuser.html', {'error': 'That username has already been taken. Please choose a new username.'})
        else:
            return render(request, 'todo/signupuser.html', {'error': 'Passwords did not match'})

        
@login_required
def currenttodos(request):
    return render(request, 'todo/currenttodos.html')

@login_required   
def logoutuser(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

def loginuser(request):
    if request.method == 'GET': #the first time the page is loaded
        return render(request, 'todo/loginuser.html', {'form':AuthenticationForm()})
    else:
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is None: # If the user doesn't exist or the password is not correct
            return render(request, 'todo/loginuser.html', {'form':AuthenticationForm(),'error': 'The Username or Password did not match'})
        else:
            login(request, user)
            return redirect('currenttodos')
