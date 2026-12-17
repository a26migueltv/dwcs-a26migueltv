from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'book_outlet/home.html')

def queries(request):
    context = {

    }
    return render(request, 'book_outlet/queries.html', context)