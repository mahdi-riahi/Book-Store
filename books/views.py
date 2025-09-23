from django.shortcuts import render, get_object_or_404, reverse, redirect
from django.views import generic
from django.urls import reverse_lazy

from .models import Book
from .forms import BookForm


class BooksListView(generic.ListView):
    template_name = 'books/books_list.html'
    context_object_name = 'books_list'

    def get_queryset(self):
        return Book.objects.all().order_by('-id')


def book_detail_view(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'books/book_detail.html', context={'book': book})


def book_create_view(request):
    form = BookForm(request.POST or None)
    if form.is_valid():
        book = form.save()
        return redirect(reverse('book_detail', args=[book.id, ]))
    return render(request, 'books/book_create.html', {'form': form, 'url_name': 'create'})


class BookUpdateView(generic.UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'books/book_create.html'


class BookDeleteView(generic.DeleteView):
    model = Book
    template_name = 'books/book_delete.html'
    success_url = reverse_lazy('books_list')
