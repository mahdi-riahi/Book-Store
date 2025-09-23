from django.shortcuts import render
from django.views import generic

from .models import Book


class BooksListView(generic.ListView):
    template_name = 'books/books_list.html'
    context_object_name = 'books_list'

    def get_queryset(self):
        return Book.objects.all()
