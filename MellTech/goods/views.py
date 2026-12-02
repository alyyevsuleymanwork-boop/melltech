from django.shortcuts import render
from goods.models import Categories
from goods.models import Products

def catalog(request):

    categories = Categories.objects.all()
    products = Products.objects.all()

    context = {
        "title": "Каталог — MELLTECH",
        "products": products,
        'categories': categories,
    }
    
    return render(request, "goods/shop.html", context) 


def product(request):
    product_data = {
        "name": "Клавиатура Mech 75",
        "type": "Аксессуары",
        "price": "12 490",
        "old": "14 990",
        "rating": "4.8",
        "reviews": "63",
        "badge": "−17%",
    }

    context = {
        "title": f'{product_data["name"]} — MELLTECH',
        "product": product_data,
    }

    return render(request, "goods/product.html", context)
