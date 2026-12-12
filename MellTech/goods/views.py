from django.shortcuts import render
from goods.models import Categories
from goods.models import Products

def catalog(request, category_slug=None):

    categories = Categories.objects.all()

    if category_slug:
        products = Products.objects.filter(category__slug=category_slug)
    else:
        products = Products.objects.all()


    context = {
        "title": "Каталог — MELLTECH",
        "products": products,
        'categories': categories,
        'catalog_slug': category_slug,
    }
    
    return render(request, "goods/shop.html", context=context) 


def product(request, product_slug):

    product = Products.objects.get(slug=product_slug)

    context = {
        "title": f'{product.name} — MELLTECH',
        "product": product,
    }

    return render(request, "goods/product.html", context=context)
