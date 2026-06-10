from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator, MaxValueValidator

class Book(models.Model):
    GENRE_CHOICES = [
        ('','Select Genere'),
        ('Fiction', 'Fiction'),
        ('Non-Fiction', 'Non-Fiction'),
        ('Science Fiction', 'Science Fiction'),
        ('Fantasy', 'Fantasy'),
        ('Mystery', 'Mystery'),
        ('Biography', 'Biography'),
        ('History', 'History'),
        ('Romance', 'Romance'),
        ('Thriller', 'Thriller'),
        ('technology', 'technology'),
        ('Other', 'Other'),
    ]

    book_title = models.CharField(max_length=200)
    book_author = models.CharField(max_length=100)
    description = models.TextField()
    genre = models.CharField(max_length=50,choices=GENRE_CHOICES)
    isbn = models.CharField(max_length=20, unique=True)
    publication_date = models.DateField()
    rating = models.FloatField(validators=[MinValueValidator(0.0), MaxValueValidator(5.0)], default=0.0)
    average_rating = models.DecimalField(max_digits=3,decimal_places=2,validators=[MinValueValidator(0.0), MaxValueValidator(5.0)], default=0.0)
    book_name = models.CharField(max_length=200,blank=True)
    book_cover = models.ImageField(upload_to='book_covers/')


    created_at = models.DateTimeField(auto_now_add=True)
    deleted_at = models.DateTimeField(null= True,blank=True)
    updated_at = models.DateTimeField(auto_now=True)    


    def __str__(self):
        return self.book_title

    def get_absolute_url(self):
        return reverse('book_detail', kwargs={'pk': self.pk})