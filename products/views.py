from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Book


def create_book(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        book = Book(title=title, author=author, price=price, description = description, image =image)
        book.save()
        return redirect('list')
    
    return render(request,'create.html')

def book_list(request):
    books = Book.objects.all()

    return render(request, 'list.html', context={'book': books})


def book_search(request):
    query = request.GET.get('q')

    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()

    return render(request, 'books_list.html', {
        'book': books,
        'query': query
    })

# Create your views here.

