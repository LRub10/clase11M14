from django.contrib.auth.decorators import permission_required
from django.shortcuts import get_object_or_404, render, redirect
from .forms import PostForm
from .models import Post
def home(request):
    return render(request, "home.html")
@permission_required("core.view_post", raise_exception=True)
def post_list(request):
    q = request.GET.get("q", "")
    posts = Post.objects.all()
    if q:
        # icontains + encadenamiento de filtros
        posts = posts.filter(title__icontains=q).filter(content__icontains=q)
    return render(request, "post_list.html", {"posts": posts, "q": q})
@permission_required("core.view_post", raise_exception=True)
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "post_detail.html", {"post": post})
@permission_required("core.add_post", raise_exception=True)
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("post_list")
    else:
        form = PostForm()
    return render(request, "post_form.html", {"form": form})