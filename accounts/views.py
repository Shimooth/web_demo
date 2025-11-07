from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from .forms import UserRegistrationForm, UserProfileForm
from .models import UserProfile


def custom_login_view(request):
    """自定义登录视图"""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"欢迎回来，{username}！")
                next_url = request.GET.get('next', 'admin:/' if user.is_admin_user() else '/')
                return redirect(next_url)
            else:
                messages.error(request, "用户名或密码错误")
        else:
            messages.error(request, "登录信息有误")
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def custom_logout_view(request):
    """自定义登出视图"""
    logout(request)
    messages.info(request, "您已成功登出")
    return redirect('/')


def register_view(request):
    """用户注册视图"""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # 创建用户配置
            UserProfile.objects.create(user=user)
            username = form.cleaned_data.get('username')
            messages.success(request, f"账户 {username} 创建成功！")
            return redirect('accounts:login')
    else:
        form = UserRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile_view(request):
    """用户配置视图"""
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "配置更新成功！")
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'accounts/profile.html', {'form': form})