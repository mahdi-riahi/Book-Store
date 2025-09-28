from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model


class Book(models.Model):
    title = models.CharField(max_length=100, null=False, blank=False, verbose_name='عنوان')
    author = models.CharField(max_length=100, null=False, blank=False, verbose_name='نویسنده')
    description = models.TextField(null=False, blank=False, verbose_name='توضیحات')
    price = models.DecimalField(decimal_places=2, max_digits=5, verbose_name='بهای کتاب')  # 999.99 $ xxx.xx
    cover = models.ImageField(upload_to='covers/', blank=True)
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.author} | {self.title}"

    def get_absolute_url(self):
        return reverse('book_detail', args=[self.id, ])

    @property
    def average_rating(self):
        """Calculate average rating for the book"""
        ratings = self.comments.exclude(rating__isnull=True).values_list('rating', flat=True)
        if ratings:
            return sum(ratings) / len(ratings)
        return 0


class Comment(models.Model):
    RATINGS = (
        (1, 'افتضاح'),
        (2, 'ضعیف'),
        (3, 'متوسط'),
        (4, 'خوب'),
        (5, 'عالی'),
    )
    RECOMMENDATIONS = (
        (True, 'بله'),
        (False, 'خیر'),
    )
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField(verbose_name=f'نظر شما درباره این کتاب')
    datetime_created = models.DateTimeField(auto_now_add=True)
    rating = models.PositiveIntegerField(choices=RATINGS, blank=True, default=3, verbose_name='امتیاز')
    recommendation = models.BooleanField(choices=RECOMMENDATIONS, blank=True, default=True,
                                         verbose_name='آیا این کتاب را به دیگران پیشنهاد میکنید؟')
    publish = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.user}: {self.text}'
