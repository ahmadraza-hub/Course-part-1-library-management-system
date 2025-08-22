from django.urls import path
from . import views

urlpatterns = [
    path("", views.landing, name="landing"),   # selection page
    path("books/", views.home, name="home"),   # user page
    path("borrow/<int:book_id>/", views.borrow_book, name="borrow"),
]
