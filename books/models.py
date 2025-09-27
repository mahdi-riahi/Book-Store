from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model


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


class Comment(models.Model):
    # RATES = (
    #     (1, 'Terrible'),
    #     (2, 'Bad'),
    #     (3, 'Average'),
    #     (4, 'Good'),
    #     (5, 'Awesome'),
    # )
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField(verbose_name=f'نظر شما درباره این کتاب')
    datetime_created = models.DateTimeField(auto_now_add=True)
    # rate = models.PositiveIntegerField(choices=RATES, blank=True)
    # recommend = models.BooleanField(primary_key=False, blank=True)

    def __str__(self):
        return f'{self.user} : {self.text}'
