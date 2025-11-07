from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile


class UserRegistrationForm(UserCreationForm):
    """用户注册表单"""
    email = forms.EmailField(required=True, label='邮箱')
    first_name = forms.CharField(max_length=30, required=True, label='姓名')
    phone = forms.CharField(max_length=20, required=False, label='电话')
    user_type = forms.ChoiceField(
        choices=[('viewer', '查看者'), ('editor', '编辑员')],
        required=True,
        label='用户类型',
        initial='viewer'
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'email', 'phone', 'user_type', 'password1', 'password2')
        labels = {
            'username': '用户名',
            'password1': '密码',
            'password2': '确认密码',
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.phone = self.cleaned_data['phone']
        user.user_type = self.cleaned_data['user_type']
        if commit:
            user.save()
        return user


class UserProfileForm(forms.ModelForm):
    """用户配置表单"""
    class Meta:
        model = UserProfile
        fields = ('theme', 'language', 'email_notifications', 'auto_save_draft')
        labels = {
            'theme': '主题',
            'language': '语言',
            'email_notifications': '邮件通知',
            'auto_save_draft': '自动保存草稿',
        }