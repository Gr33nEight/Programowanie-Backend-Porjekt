from django.urls import path
from . import views

app_name = "sklep"

urlpatterns = [
    path("", views.product_list, name="products"),
    path("categories/", views.category_list, name="categories"),
    path("product/<int:id>/", views.product_detail, name="product_detail"),
]