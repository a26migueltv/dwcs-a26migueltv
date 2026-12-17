from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Todo
from .forms import TodoForm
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
    todos = Todo.objects.filter(user=request.user,  datecompleted__isnull=True)
    return render(request, 'todo/currenttodos.html', {'todos':todos})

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

@login_required
def viewtodo(request, todo_pk):
    todo = get_object_or_404(Todo, pk=todo_pk, user=request.user)
    if request.method =='GET':
        form = TodoForm(instance=todo)
        return render(request, 'todo/viewtodo.html', {'todo':todo, 'form':form})
    else:
        try:
            form = TodoForm(request.POST, instance=todo)
            form.save()
            return redirect('currenttodos')
        except ValueError:
            return render(request, 'todo/viewtodo.html', {'todo':todo, 'form':form, 'error': 'Bad Info'})
