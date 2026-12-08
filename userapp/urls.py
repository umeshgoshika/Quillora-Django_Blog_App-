from django.urls import path

from userapp import views as user_views

from django.contrib.auth import views as auth_views

urlpatterns = [
    path("logout/", user_views.logout_view, name="logout-page"),

    path('login/', auth_views.LoginView.as_view(
        template_name='user/login.html'), name="login-page"),

    path('register/',user_views.register_view, name="register-page"),

    path('profile/',user_views.profile_view, name="profile-page"),

]


