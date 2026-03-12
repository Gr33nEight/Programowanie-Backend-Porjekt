from django.shortcuts import render
from .models import Produkt

def produkt_list(request):
    produkty = Produkt.objects.all()
    return render(
        request,
        "sklep/list.html",
        {"produkty": produkty}
    )