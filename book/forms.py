from django import forms
from book.models import Book 

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['book_title', 'book_author', 'description', 'genre', 'isbn', 'publication_date', 'rating', 'average_rating', 'book_name', 'book_cover']

        widgets = {
           'book_title': forms.TextInput(attrs={'class': 'form-control'}),
           'book_author': forms.TextInput(attrs={'class': 'form-control'}),
           'description': forms.Textarea(attrs={'class': 'form-control'}),
           'genre': forms.Select(attrs={'class': 'form-control'}),
           'isbn': forms.TextInput(attrs={'class': 'form-control'}),
           'publication_date': forms.DateInput(
            attrs={'class': 'form-control', 'type': 'date'}
          ),
          'rating': forms.NumberInput(attrs={'class': 'form-control'}),
          'average_rating': forms.NumberInput(attrs={'class': 'form-control'}),
          'book_name': forms.TextInput(attrs={'class': 'form-control'}),
          'book_cover': forms.FileInput(attrs={'class': 'form-control'}),
}