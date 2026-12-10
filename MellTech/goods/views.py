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


def product(request, product_slug):

    product = Products.objects.get(slug=product_slug)

    context = {
        "title": f'{product.name} — MELLTECH',
        "product": product,
    }

    return render(request, "goods/product.html", context)
