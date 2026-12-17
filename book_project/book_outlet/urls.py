from django.urls import path
from . import views


app_name = 'book_outlet'

urlpatterns = [
    path('', views.home, name="home"),
    path('queries/', views.queries, name='queries'),
]