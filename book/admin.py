from django.contrib import admin
from .models import Book
# Register your models here.

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('book_title',
    'book_author',
    'genre', 
    'publication_date', 
    'book_name',
    'book_cover',
    'rating')
   