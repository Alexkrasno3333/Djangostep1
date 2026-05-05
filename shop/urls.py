from django.urls import path
from . import views

urlpatterns = [
    path("category/", views.categoria, name="category"),
    path("price/", views.price, name="price"),
    path("product/", views.product, name="product"),
]