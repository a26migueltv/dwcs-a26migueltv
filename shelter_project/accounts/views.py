from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.db import IntegrityError


def signupuser(request):
    if request.method == 'GET':  # first time: empty form
        return render(request, 'accounts/signup.html', {'form': UserCreationForm()})
    else:  # the user has submitted the form
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(request.POST['username'], password=request.POST['password1'])
                user.save()
                login(request, user)
                return redirect('home')
            except IntegrityError:  # the username already exists
                return render(request, 'accounts/signup.html', {
                    'form': UserCreationForm(),
                    'error': 'That username has already been taken. Please choose a new username.'})
        else:
            return render(request, 'accounts/signup.html', {
                'form': UserCreationForm(),
                'error': 'Passwords did not match'})


def loginuser(request):
    if request.method == 'GET':
        return render(request, 'accounts/login.html', {'form': AuthenticationForm()})
    else:
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user is None:  # wrong username or password
            return render(request, 'accounts/login.html', {
                'form': AuthenticationForm(),
                'error': 'Username and password did not match'})
        else:
            login(request, user)
            return redirect('home')


def logoutuser(request):
    if request.method == 'POST':
        logout(request)
    return redirect('home')