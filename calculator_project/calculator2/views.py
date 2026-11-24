from django.shortcuts import render
import math

# Create your views here.
def home(request):
    return render(request, 'calculator/home.html')

def result(request):
    bill=float(request.GET.get('bill', 0))
    tip=int(request.GET.get('tip', 10))
    people=int(request.GET.get('people', 1))
    roundup = request.GET.get('roundup') == 'on'
    #cálculos
    tip_amount = bill * tip/100
    total = bill + tip_amount
    per_person = total/people
    if roundup:
        per_person = math.ceil(per_person)


    return render(request, 'calculator/result.html', {
        'bill': bill,
        'tip': tip,
        'tip_amount': tip_amount,
        'total': total,
        'per_person': per_person,
        'people': people,
    })

def about(request):
    return render(request, 'calculator/about.html')




