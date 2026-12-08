
from django.shortcuts import render,redirect

from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from userapp.forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm


def logout_view(request):
    logout(request)
    return render(request, 'user/logout.html')


def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request,f"Account created for {user.username} successfully!")
            return redirect('login-page')
        else:
            print(form.errors)  # Shows errors in terminal
            messages.warning(
                request, "Account not created. Check the errors below." )

    else:
        form = UserRegisterForm()
    context = {
        'form': form
    }

    return render(request, 'user/register.html', context)


from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import UserUpdateForm, ProfileUpdateForm  # Ensure your form names match exactly


@login_required(login_url='/user/login/')
def profile_view(request):
    # Automatically fetches the profile, or creates it if it doesn't exist
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('profile-page')  # Change 'profile' to your actual profile URL name
        else:
            messages.warning(request, f'your profile does not updated!')
            return redirect('profile-page')

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)  # Safe local variable usage

    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    return render(request, 'user/profile.html', context)


'''
@login_required(login_url='/user/login/')
def profile_view(request):
    if request.method == 'POST':
        pass
    else:
        context = {
            "user" : request.user
        }
        return render(request, 'user/profile.html', context)
'''
