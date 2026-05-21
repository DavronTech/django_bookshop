from django.urls import path
from django.urls import path
from .views import create_book,book_list,book_search

urlpatterns = [
    path('create/', create_book, name='create_book'),
    path('list', book_list, name = 'list'),
    path('', book_search, name ='book_search'),
]