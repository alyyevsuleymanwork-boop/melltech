from django.shortcuts import render

# Create your views here.
def index(request):
    context = {
        'title': 'О магазине — MELLTECH',
        'return': '30 дней',
        'guarantee': '2 годa',
        'care': '24/7',
        'email': 'hello@melltech.ru',
        'phone_number': '8 800 555-35-35'
    }

    return render(request, 'main/about.html', context)