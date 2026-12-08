from django.urls import path

from blog import views

urlpatterns = [
    # path('',views.home_view, name='home-page'),
    path('',views.PostListView.as_view(),name='home-page'),
    path('post/create/',views.PostCreateView.as_view(),name='post-create'),
    path('post/<int:pk>/detail/',views.PostDetailView.as_view(),name='post-detail'),
    path('post/<int:pk>/update/',views.PostUpdateView.as_view(),name='post-update'),
    path('post/<int:pk>/delete/',views.PostDeleteView.as_view(),name='post-delete'),
    path('user/<str:username>/posts/',views.UserPostListView.as_view(),name='user-posts'),
]