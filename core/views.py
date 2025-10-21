from django.shortcuts import render
from .models import Dish

def index(request):
    asosiy = Dish.objects.filter(kategoriyasi = 'Asosiy taomlar')
    salat = Dish.objects.filter(kategoriyasi='Salatlar')
    shirinlik = Dish.objects.filter(kategoriyasi='Shirinliklar')
    ichimlik = Dish.objects.filter(kategoriyasi='Ichimliklar')

    taomlar = []


    if asosiy:
        taomlar.append(
            {
                'turi':'Asosiy taomlar',
                'taomlar':asosiy

            }
        )
    if salat:
        taomlar.append(
            {
                'turi':'Salatlar',
                'taomlar':salat

            }
        )
    if shirinlik:
        taomlar.append(
            {
                'turi':'Shirinliklar',
                'taomlar':shirinlik

            }
        )
    if ichimlik:
        taomlar.append(
            {
                'turi':'Ichimliklar',
                'taomlar':ichimlik

            }
        )
    return render(request, 'core/index.html', {'taomlar': taomlar,'tab':'Barcha Taomlar'})


def kategoriya(request):
    k = request.GET.get('k')
    natija = Dish.objects.filter(kategoriyasi=k)

    taomlar = []  
    taomlar.append({
        'turi': k,
        'taomlar': natija
    })

    return render(request, 'core/index.html', {'taomlar': taomlar, 'tab': k})

