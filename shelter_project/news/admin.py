from django.contrib import admin
from .models import Post


class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'date')
    list_filter = ('author',)
    readonly_fields = ('created',)


admin.site.register(Post, PostAdmin)