#!/usr/bin/env python
"""
宿迁市科技局官网 - 快速安装脚本
"""
import os
import sys
import subprocess
import django
from pathlib import Path

def run_command(command, description):
    """执行命令并显示结果"""
    print(f"\n{'='*50}")
    print(f"正在执行: {description}")
    print(f"命令: {command}")
    print(f"{'='*50}")

    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ 执行成功!")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print("❌ 执行失败!")
        print(f"错误信息: {e.stderr}")
        return False

def check_requirements():
    """检查系统要求"""
    print("检查系统要求...")

    # 检查Python版本
    if sys.version_info < (3, 8):
        print("❌ Python版本过低，需要Python 3.8+")
        return False
    print(f"✅ Python版本: {sys.version}")

    # 检查必要的模块
    required_modules = ['pip', 'mysql']
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} 已安装")
        except ImportError:
            print(f"❌ {module} 未安装")
            return False

    return True

def setup_project():
    """设置项目"""
    print("🚀 开始设置宿迁市科技局官网...")

    # 1. 检查系统要求
    if not check_requirements():
        print("❌ 系统要求检查失败，请先安装必要的软件")
        return False

    # 2. 安装依赖
    if not run_command("pip install -r requirements_django.txt", "安装Python依赖包"):
        return False

    # 3. 设置环境变量
    env_file = Path('.env')
    env_example = Path('.env.example')

    if not env_file.exists() and env_example.exists():
        print("创建环境配置文件...")
        with open(env_example, 'r', encoding='utf-8') as f:
            content = f.read()
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print("✅ 已创建 .env 文件，请根据实际情况修改配置")

    # 4. 数据库迁移
    if not run_command("python manage.py makemigrations", "创建数据库迁移文件"):
        return False

    if not run_command("python manage.py migrate", "执行数据库迁移"):
        return False

    # 5. 创建超级管理员
    admin_created = run_command("python scripts/create_admin.py", "创建管理员用户")

    # 6. 初始化示例数据
    data_initialized = run_command("python scripts/init_data.py", "初始化示例数据")

    # 7. 收集静态文件
    if not run_command("python manage.py collectstatic --noinput", "收集静态文件"):
        return False

    # 显示完成信息
    print(f"\n{'='*60}")
    print("🎉 项目设置完成!")
    print(f"{'='*60}")
    print("✅ 安装完成的项目组件:")
    print("  • Django框架和依赖包")
    print("  • 数据库表结构")
    if admin_created:
        print("  • 管理员用户账户")
    if data_initialized:
        print("  • 示例新闻和通知数据")
    print("  • 静态文件")

    print(f"\n🚀 启动方式:")
    print("  python manage.py runserver")

    print(f"\n🌐 访问地址:")
    print("  • 前台网站: http://127.0.0.1:8000")
    print("  • 管理后台: http://127.0.0.1:8000/admin")

    print(f"\n📝 默认管理员账户:")
    print("  • 用户名: admin")
    print("  • 密码: admin123456")
    print("  (请在首次登录后修改密码)")

    print(f"\n⚠️  重要提醒:")
    print("  • 请检查 .env 文件中的数据库配置")
    print("  • 生产环境请修改 SECRET_KEY")
    print("  • 建议修改默认管理员密码")

    return True

def main():
    """主函数"""
    print("宿迁市科技局官网 - Django版本")
    print("=" * 50)

    # 检查是否在正确的目录
    if not Path('manage.py').exists():
        print("❌ 请在项目根目录下运行此脚本")
        sys.exit(1)

    try:
        success = setup_project()
        if success:
            print(f"\n🎯 设置完成! 现在可以启动项目了.")
        else:
            print(f"\n❌ 设置失败，请检查错误信息并重试.")
            sys.exit(1)
    except KeyboardInterrupt:
        print(f"\n\n⏹️  用户中断操作")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ 发生未知错误: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()