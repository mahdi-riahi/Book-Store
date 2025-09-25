from django.db import models
from django.urls import reverse


class Book(models.Model):
    title = models.CharField(max_length=100, null=False, blank=False, verbose_name='عنوان')
    author = models.CharField(max_length=100, null=False, blank=False, verbose_name='نویسنده')
    description = models.TextField(null=False, blank=False, verbose_name='توضیحات')
    price = models.DecimalField(decimal_places=2, max_digits=5, verbose_name='بهای کتاب')  # 999.99 $ xxx.xx
    cover = models.ImageField(upload_to='covers/', blank=True)

    def __str__(self):
        return f"{self.author} | {self.title}"

    def get_absolute_url(self):
        return reverse('book_detail', args=[self.id, ])
