from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.all_posts, name="all_posts"),
    path('<int:post_id>/', views.detail, name='detail'),
    path('create/', views.create_post, name='create'),
    path('<int:post_id>/edit/', views.edit_post, name='edit'),
    path('<int:post_id>/delete/', views.delete_post, name='delete'),
]