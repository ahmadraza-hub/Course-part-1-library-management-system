from django.db import models


from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    cover_image = models.ImageField(upload_to='books/covers/', blank=True, null=True)  # <-- NEW
    file = models.FileField(upload_to='books/pdfs/', blank=True, null=True)
    available_copies = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.title



# class Book(models.Model):
#     title = models.CharField(max_length=200)
#     author = models.CharField(max_length=200)
#     description = models.TextField(blank=True, null=True)
#     file = models.FileField(upload_to='books/pdfs/', blank=True, null=True)
#     available_copies = models.PositiveIntegerField(default=1)

#     def __str__(self):
#         return self.title


class Borrow(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    borrowed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} borrowed {self.book.title}"
