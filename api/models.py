from django.db import models
from django.core.validators import MinValueValidator

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

class Book(models.Model):
    title = models.CharField(max_length=200)
    year = models.IntegerField(validators=[MinValueValidator(0)])
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')

class Copy(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='copies')
    # Możesz dodać dodatkowe pola, jeśli Symfony je miało, np. status