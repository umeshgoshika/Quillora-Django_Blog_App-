from gc import get_objects

from django.shortcuts import render, get_object_or_404
from django.urls import reverse_lazy

from blog.models import Post

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import redirect_to_login

from django.contrib.auth.models import User

from django.shortcuts import get_object_or_404

# Display all posts
class PostListView(ListView):
    model = Post
    context_object_name = 'post_list'
    template_name = 'blog/home.html'
    ordering = ['-date_posted']


# Create post (Login required)
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    fields = ['title', 'content']
    context_object_name = 'form'
    template_name = 'blog/post_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    success_url = reverse_lazy('home-page')


# Display single post
class PostDetailView(DetailView):
    model = Post
    context_object_name = 'post'
    template_name = 'blog/post_detail.html'


# Update post
class PostUpdateView(LoginRequiredMixin,UserPassesTestMixin, UpdateView):
    model = Post
    fields = ['title', 'content']
    context_object_name = 'form'
    template_name = 'blog/post_form.html'

    login_url = '/user/login/'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


    def test_func(self):
        post = self.get_object()
        if post.author == self.request.user:
            return True
        return False


    def handle_no_permission(self):
        return redirect_to_login(
            self.request.get_full_path(),
            self.get_login_url(),
            self.get_redirect_field_name()
        )

class PostDeleteView(LoginRequiredMixin,UserPassesTestMixin, DeleteView):
    model = Post
    context_object_name = 'post'
    template_name = 'blog/post_delete.html'

    login_url = '/user/login/'

    success_url = reverse_lazy('home-page')


    def test_func(self):
        post = self.get_object()
        if post.author == self.request.user:
            return True
        return False


    def handle_no_permission(self):
        return redirect_to_login(
            self.request.get_full_path(),
            self.get_login_url(),
            self.get_redirect_field_name()
        )

class UserPostListView(LoginRequiredMixin, ListView):
    model = Post
    context_object_name = 'user_posts'
    template_name = 'blog/user_posts.html'

    ordering = ['-date_posted']

    def get_queryset(self):
        user = get_object_or_404(
            User,
            username=self.kwargs.get('username')
        )

        return Post.objects.filter(author=user)

# function-based views

# def home_view(request):
#     # db --> orm --> queryset --> context ---> template
#     post_list= Post.objects.all().order_by('-date_posted') # <QuerySet []> |  <QuerySet [{..}, {..}]>
#
#     context = {
#         'post_list':post_list
#     }
#
#
#     return render(request,'blog/home.html',context)