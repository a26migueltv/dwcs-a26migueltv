from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm
# Create your views here.
def all_posts(request):
    posts = Post.objects.order_by('-date')
    return render(request, 'news/all_posts.html', {'posts': posts})

def detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    return render(request, 'news/detail.html', {'post': post})


@login_required
def create_post(request):
    if request.method == 'GET':
        return render(request, 'news/post_form.html', {'form': PostForm(), 'title': 'Write news'})
    else:  # post method
        try:
            form = PostForm(request.POST, request.FILES)
            newpost = form.save(commit=False)  # it creates the object but doesn't save it yet
            newpost.author = request.user
            newpost.save()
            return redirect('news:all_posts')
        except ValueError:
            return render(request, 'news/post_form.html',
                          {'form': form, 'title': 'Write news',
                           'error': 'Bad data passed in. Check the fields and try again.'})

@login_required
def edit_post(request, post_id):
    # Only the owner can edit it: for other users it does not exist (404)
    post = get_object_or_404(Post, pk=post_id, author=request.user)
    if request.method == 'GET':
        form = PostForm(instance=post)
        return render(request, 'news/post_form.html',
                      {'form': form, 'post': post, 'title': 'Edit ' + post.title})
    else:
        try:
            form = PostForm(request.POST, request.FILES, instance=post)
            form.save()
            return redirect('news:detail', post.id)
        except ValueError:
            return render(request, 'news/post_form.html',
                          {'form': form, 'post': post, 'title': 'Edit ' + post.title,
                           'error': 'Bad data passed in. Check the fields and try again.'})

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, pk=post_id, author=request.user)
    if request.method == 'POST':
        post.delete()
        return redirect('all_posts')
    return redirect('news:detail', post.id)

