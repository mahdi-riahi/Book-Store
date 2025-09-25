from django.contrib import admin

from .models import Book


class BookAdmin(admin.ModelAdmin):
    ordering = ('title', 'price', )
    list_display = ('title', 'author', 'price', 'cover', )


admin.site.register(Book, BookAdmin)
