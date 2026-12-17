from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Animal
from .forms import AnimalForm
from news.models import Post
# Create your views here.
def home(request):
    animals = Animal.objects.filter(adopted_date__isnull=True).order_by('-arrival_date')
    latest_posts = Post.objects.order_by('-date')[:3]
    return render(request, 'animals/home.html', {'animals': animals, 'latest_posts': latest_posts})

def detail(request, animal_id):
    animal = get_object_or_404(Animal, pk=animal_id)
    return render(request, 'animals/detail.html', {'animal': animal})

@login_required
def create_animal(request):
    if request.method == 'GET':
        return render(request, 'animals/animal_form.html', {'form': AnimalForm(), 'title': 'Add animal'})
    else:  # post method
        try:
            form = AnimalForm(request.POST, request.FILES)
            newanimal = form.save(commit=False)  # it creates the object but doesn't save it yet
            newanimal.user = request.user
            newanimal.save()
            return redirect('my_animals')
        except ValueError:
            return render(request, 'animals/animal_form.html',
                          {'form': form, 'title': 'Add animal',
                           'error': 'Bad data passed in. Check the fields and try again.'})
@login_required
def my_animals(request):
    animals = Animal.objects.filter(user=request.user).order_by('-arrival_date')
    return render(request, 'animals/my_animals.html', {'animals': animals})


def adopted_animals(request):
    animals = Animal.objects.filter(adopted_date__isnull=False).order_by('-adopted_date')
    return render(request, 'animals/adopted.html', {'animals': animals})

@login_required
def edit_animal(request, animal_id):
    # Only the owner can edit it: for other users it does not exist (404)
    animal = get_object_or_404(Animal, pk=animal_id, user=request.user)
    if request.method == 'GET':
        form = AnimalForm(instance=animal)
        return render(request, 'animals/animal_form.html',
                      {'form': form, 'animal': animal, 'title': 'Edit ' + animal.name})
    else:
        try:
            form = AnimalForm(request.POST, request.FILES, instance=animal)
            form.save()
            return redirect('detail', animal.id)
        except ValueError:
            return render(request, 'animals/animal_form.html',
                          {'form': form, 'animal': animal, 'title': 'Edit ' + animal.name,
                           'error': 'Bad data passed in. Check the fields and try again.'})


@login_required
def delete_animal(request, animal_id):
    animal = get_object_or_404(Animal, pk=animal_id, user=request.user)
    if request.method == 'POST':
        animal.delete()
        return redirect('my_animals')
    return redirect('detail', animal.id)


@login_required
def adopt_animal(request, animal_id):
    animal = get_object_or_404(Animal, pk=animal_id, user=request.user)
    if request.method == 'POST':
        animal.adopted_date = timezone.now()
        animal.save()
        return redirect('my_animals')
    return redirect('detail', animal.id)