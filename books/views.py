from django.shortcuts import render, get_object_or_404, reverse, redirect
from django.views import generic
from django.urls import reverse_lazy
from django.core.paginator import Paginator
from django.contrib.auth import get_user_model

from .models import Book
from .forms import CommentForm


class BooksListView(generic.ListView):
    template_name = 'books/books_list.html'
    context_object_name = 'books_list'
    paginate_by = 6

    def get_queryset(self):
        return Book.objects.all().order_by('-id')


def book_detail_view(request, pk):
    # find book obj
    book = get_object_or_404(Book, pk=pk)
    # find book comments
    comments = book.comments.filter(publish=True).order_by('-datetime_created', )
    # paginate comment
    paginator = Paginator(comments, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    # comment form
    comment_form = CommentForm(request.POST or None)
    if comment_form.is_valid() and request.user in get_user_model().objects.all():
        new_comment = comment_form.save(commit=False)
        new_comment.user = request.user
        new_comment.book = book
        new_comment.save()
        return redirect('book_detail', pk=pk)
    return render(request, 'books/book_detail.html', context={
        'book': book,
        'comment_form': comment_form,
        'page_obj': page_obj,
    })


class BookCreateView(generic.CreateView):
    model = Book
    fields = ('title', 'author', 'description', 'price', 'cover',)
    template_name = 'books/book_create.html'


class BookUpdateView(generic.UpdateView):
    model = Book
    fields = ('title', 'author', 'description', 'price', 'cover',)
    template_name = 'books/book_update.html'


class BookDeleteView(generic.DeleteView):
    model = Book
    template_name = 'books/book_delete.html'
    success_url = reverse_lazy('books_list')
