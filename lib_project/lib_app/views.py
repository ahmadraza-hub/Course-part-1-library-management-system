from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Book, Borrow

def home(request):
    books = Book.objects.all()
    return render(request, "lib_app/home.html", {"books": books})

def borrow_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        if book.available_copies > 0:
            Borrow.objects.create(book=book, name=name, email=email)
            book.available_copies -= 1
            book.save()
            messages.success(request, f"You have successfully borrowed {book.title}")
        else:
            messages.error(request, f"Sorry, {book.title} is not available.")
        return redirect("home")
    return render(request, "lib_app/borrow.html", {"book": book})

def landing(request):
    return render(request, "lib_app/landing.html")

