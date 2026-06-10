from django.shortcuts import render,redirect
from book.forms import BookForm
from book.models import Book
from django.contrib import messages


def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request,'book created successfully!')
            return redirect('book_create')
        else:
            print(form.errors)
        # pass
    else:
        form = BookForm()
    return render(request,'book/book_form.html',{'form':form})

def book_list(request):
    books = Book.objects.all().order_by('created_at')
    return render(request,'book/book_list.html',{
        'books':books})

def book_detail(request,pk):
    book = Book.objects.get(pk=pk)
    return render(request,'book/book_detail.html',{'book':book})


def book_update(request,pk):
    book = Book.objects.get(pk=pk)
    if request.method == "POST":
        pass
    else:
        form = BookForm(instance=book)
    return render(request,'book/book_form.html',{'form':form})