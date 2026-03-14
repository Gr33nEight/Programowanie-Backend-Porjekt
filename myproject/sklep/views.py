from django.shortcuts import render, get_object_or_404
from .models import Produkt, Kategoria


def product_list(request):
    products = Produkt.objects.all()
    return render(
        request,
        "sklep/products.html",
        {"products": products}
    )


def category_list(request):
    categories = Kategoria.objects.all()
    return render(
        request,
        "sklep/categories.html",
        {"categories": categories}
    )


def product_detail(request, id):
    product = get_object_or_404(Produkt, p_key=id)
    return render(
        request,
        "sklep/product_detail.html",
        {"product": product}
    )