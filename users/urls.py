from django.urls import path

from . import views

urlpatterns = [
    path("first_name", views.information_name, name="first_name"),
    path("last_name",views.information_female, name="last_name"),
    path(" email ",views. information_email,name="email" ),
    path("password",views.information_password,name="password")

]