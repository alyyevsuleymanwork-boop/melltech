from django.shortcuts import render
from django.core.paginator import Paginator
from goods.models import Categories
from goods.models import Products

def catalog(request, category_slug=None, page=1):

    categories = Categories.objects.all()

    if category_slug:
        products = Products.objects.filter(category__slug=category_slug)

    else:
        products = Products.objects.all()


    paginator = Paginator(products, 2)

    current_page = paginator.page(page)


    context = {
        "title": "Каталог — MELLTECH",
        "products": current_page,
        'categories': categories,
        'catalog_slug': category_slug,
    }
    
    return render(request, "goods/shop.html", context=context) 


def product(request, product_slug, page=1):

    product = Products.objects.get(slug=product_slug)

    context = {
        "title": f'{product.name} — MELLTECH',
        "product": product,
    }

    return render(request, "goods/product.html", context=context)
