from django.urls import path
from . import views

app_name = 'sklep'

urlpatterns = [
    path('', views.produkt_list, name='produkt_list'),
]