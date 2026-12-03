from django.urls import path
from . import views

urlpatterns = [
    path("", views.Home, name="home"),
    path("home", views.Home, name="home2"),
    path("create", views.Create, name="create"),
    path("edit/<int:empid>", views.Edit, name="edit"),
    path("delete/<int:empid>", views.Delete, name="delete"),
    path("exception", views.ExceptionView, name="exception"),
    path("success", views.Success, name="success"),
]