from django.db import models
from django.core.validators import (
    MinValueValidator, MaxValueValidator, MinLengthValidator, RegexValidator,
)
from django.urls import reverse

from .validators import validate_capitalized


class Country(models.Model):
    name = models.CharField(max_length=80)
    code = models.CharField(
        max_length=2,
        unique=True,
        validators=[RegexValidator(r'^[A-Z]{2}$', 'Use two capital letters, e.g. ES.')],
    )

    class Meta:
        verbose_name_plural = 'Countries'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.code})'


class Address(models.Model):
    street = models.CharField(max_length=250)
    postal_code = models.CharField(
        max_length=5,
        validators=[RegexValidator(r'^\d{5}$', 'The postal code must have 5 digits.')],
    )
    city = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = 'Address Entries'

    def __str__(self):
        return f'{self.street}, {self.postal_code} {self.city}'


class Author(models.Model):
    first_name = models.CharField(max_length=100, validators=[validate_capitalized])
    last_name = models.CharField(max_length=100, validators=[validate_capitalized])
    address = models.OneToOneField(
        Address,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='author',
    )

    class Meta:
        ordering = ['last_name', 'first_name']

    def full_name(self):
        return f'{self.first_name} {self.last_name}'

    def __str__(self):
        return self.full_name()


class Book(models.Model):
    title = models.CharField(
        max_length=80,
        db_index=True,
        validators=[MinLengthValidator(2)],
    )
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    is_bestselling = models.BooleanField(default=False)
    cover = models.ImageField(upload_to='covers', blank=True)
    author = models.ForeignKey(
        Author,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='books',
    )
    published_countries = models.ManyToManyField(
        Country,
        blank=True,
        related_name='books',
    )

    class Meta:
        ordering = ['title']

    def get_absolute_url(self):
        return reverse('book_outlet:book_detail', args=[self.pk])

    def __str__(self):
        return f'{self.title} ({self.rating})'


class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
    user_name = models.CharField(max_length=100)
    review_text = models.TextField(max_length=300)
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return f'{self.user_name} on {self.book.title}'
