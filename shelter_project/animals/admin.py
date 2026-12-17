from django.contrib import admin
from .models import Animal


class AnimalAdmin(admin.ModelAdmin):
    list_display = ('name', 'species', 'user', 'adopted_date')
    list_filter = ('species', 'user')


admin.site.register(Animal, AnimalAdmin)