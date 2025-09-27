from django.contrib import admin

from .models import Book,Comment


class BookAdmin(admin.ModelAdmin):
    ordering = ('title', 'price', )
    list_display = ('title', 'author', 'price', 'cover', )


admin.site.register(Book, BookAdmin)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    ordering = ('-user', )
    list_display = ('user', 'book', 'text', 'datetime_created',)
