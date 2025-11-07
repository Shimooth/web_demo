"""
创建超级管理员脚本
"""
import os
import sys
import django

# 添加项目路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'suqian_kj.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.models import UserProfile

User = get_user_model()

def create_admin_user():
    """创建管理员用户"""
    username = os.getenv('ADMIN_USERNAME', 'admin')
    email = os.getenv('ADMIN_EMAIL', 'admin@suqian.gov.cn')
    password = os.getenv('ADMIN_PASSWORD', 'admin123456')

    # 检查用户是否已存在
    if User.objects.filter(username=username).exists():
        print(f"管理员用户 '{username}' 已存在")
        return

    # 创建管理员用户
    try:
        user = User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
            first_name='系统管理员',
            user_type='admin'
        )

        # 创建用户配置
        UserProfile.objects.create(user=user)

        print(f"管理员用户 '{username}' 创建成功")
        print(f"用户名: {username}")
        print(f"邮箱: {email}")
        print(f"密码: {password}")
        print("请登录后修改密码")

    except Exception as e:
        print(f"创建管理员用户失败: {e}")

if __name__ == '__main__':
    create_admin_user()