from django.contrib import admin
from .models import Country, Address, Author, Book, Review
class ReviewInline(admin.TabularInline):
    model = Review
    extra = 0
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'rating', 'is_bestselling')
    list_filter = ('author', 'rating', 'is_bestselling', 'published_countries')
    search_fields = ('title', 'author__last_name')
    filter_horizontal = ('published_countries',)
    inlines = [ReviewInline]
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'address')
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'book', 'rating', 'created')
    list_filter = ('rating', 'book')
    readonly_fields = ('created',)
    
admin.site.register(Country)
admin.site.register(Address)
admin.site.register(Author, AuthorAdmin)
admin.site.register(Book, BookAdmin)
admin.site.register(Review, ReviewAdmin)