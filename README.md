# 宿迁市科技局官网 - Django版本

这是宿迁市科技局的官方网站，基于Django 4.2框架开发，用于发布新闻动态、通知公告和管理政务信息。

## 🚀 功能特性

### 前台功能
- **首页展示** - 轮播图、置顶新闻、分类新闻展示
- **新闻管理** - 分类浏览、搜索功能、分页显示
- **通知公告** - 类型筛选、重要通知标识、过期检测
- **响应式设计** - 支持PC端和移动端访问
- **用户认证** - 登录注册、权限管理

### 后台功能
- **Django Admin** - 强大的后台管理界面
- **内容管理** - 新闻、通知的增删改查
- **用户管理** - 多角色用户权限控制
- **数据统计** - 浏览量统计、数据分析

## 🛠️ 技术栈

- **后端框架**: Django 4.2.7
- **数据库**: MySQL 8.0 (PyMySQL驱动)
- **前端框架**: Bootstrap 5.1.3
- **认证系统**: Django内置认证 + 自定义用户模型
- **模板引擎**: Django Templates
- **静态文件**: Django Static Files

## 📋 系统要求

- Python 3.8+
- MySQL 5.7+ / MySQL 8.0+
- Redis (可选，用于缓存)

## 📦 安装部署

### 1. 克隆项目
```bash
git clone <repository-url>
cd web_demo
```

### 2. 创建虚拟环境
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```

### 3. 安装依赖
```bash
pip install -r requirements_django.txt
```

### 4. 数据库配置
```bash
# 创建数据库
mysql -u root -p
CREATE DATABASE web_demo CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，配置数据库连接信息
```

### 5. 数据库迁移
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. 创建超级管理员
```bash
# 方式1: 使用Django命令
python manage.py createsuperuser

# 方式2: 使用脚本
python scripts/create_admin.py
```

### 7. 初始化示例数据
```bash
python scripts/init_data.py
```

### 8. 收集静态文件
```bash
python manage.py collectstatic
```

### 9. 启动开发服务器
```bash
python manage.py runserver
```

访问 http://127.0.0.1:8000 查看网站

## 📁 项目结构

```
web_demo/
├── manage.py                    # Django管理脚本
├── requirements_django.txt      # Python依赖
├── .env.example                 # 环境变量示例
├── README.md                    # 项目说明
├── suqian_kj/                   # 项目配置目录
│   ├── __init__.py
│   ├── settings.py              # Django设置
│   ├── urls.py                  # 主URL配置
│   ├── wsgi.py                  # WSGI配置
│   └── asgi.py                  # ASGI配置
├── news/                        # 新闻应用
│   ├── models.py                # 新闻数据模型
│   ├── views.py                 # 新闻视图
│   ├── urls.py                  # 新闻URL路由
│   ├── admin.py                 # 后台管理
│   ├── apps.py                  # 应用配置
│   └── __init__.py
├── notices/                     # 通知应用
│   ├── models.py                # 通知数据模型
│   ├── views.py                 # 通知视图
│   ├── urls.py                  # 通知URL路由
│   ├── admin.py                 # 后台管理
│   ├── apps.py                  # 应用配置
│   └── __init__.py
├── accounts/                    # 用户应用
│   ├── models.py                # 用户数据模型
│   ├── views.py                 # 用户视图
│   ├── urls.py                  # 用户URL路由
│   ├── forms.py                 # 用户表单
│   ├── admin.py                 # 后台管理
│   ├── apps.py                  # 应用配置
│   └── __init__.py
├── templates/                   # 模板文件
│   ├── base.html                # 基础模板
│   ├── 404.html                 # 404错误页面
│   ├── news/                    # 新闻模板
│   │   ├── home.html            # 首页模板
│   │   ├── news_list.html       # 新闻列表
│   │   └── news_detail.html     # 新闻详情
│   ├── notices/                 # 通知模板
│   │   ├── notice_list.html     # 通知列表
│   │   └── notice_detail.html   # 通知详情
│   └── accounts/                # 用户模板
│       └── login.html           # 登录页面
├── static/                      # 静态文件
│   ├── css/style.css            # 主样式文件
│   ├── js/main.js               # JavaScript文件
│   └── images/                  # 图片资源
├── media/                       # 用户上传文件
├── scripts/                     # 脚本文件
│   ├── create_admin.py          # 创建管理员脚本
│   └── init_data.py             # 初始化数据脚本
└── staticfiles/                 # 收集的静态文件
```

## 👥 用户角色权限

### 管理员 (admin)
- 访问Django管理后台
- 管理所有新闻和通知
- 用户管理权限
- 系统配置权限

### 编辑员 (editor)
- 发布和管理新闻
- 编辑通知内容
- 查看统计数据

### 查看者 (viewer)
- 查看已发布的内容
- 基本浏览权限

## 🔧 配置说明

### 环境变量配置
```bash
# Django配置
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

# 数据库配置
DB_NAME=web_demo
DB_USER=root
DB_PASSWORD=your-database-password
DB_HOST=127.0.0.1
DB_PORT=3306

# 管理员配置
ADMIN_USERNAME=admin
ADMIN_EMAIL=admin@suqian.gov.cn
ADMIN_PASSWORD=admin123456
```

### 数据库设置
项目使用MySQL数据库，确保：
1. 数据库字符集为 `utf8mb4`
2. 排序规则为 `utf8mb4_unicode_ci`
3. 用户具有创建表和修改表的权限

## 🎯 核心功能说明

### 新闻管理
- 支持多分类新闻（政务动态、政策文件、通知公告、科技资讯）
- 置顶新闻功能
- 新闻摘要自动生成
- 浏览量统计
- 搜索和筛选功能

### 通知公告
- 支持多种通知类型（政策通知、工作公告、管理办法、重要活动）
- 重要通知标识
- 自动过期检测
- 附件下载功能
- 打印功能

### 用户系统
- 自定义用户模型
- 多角色权限管理
- 用户配置文件
- 会话管理

## 🚀 部署指南

### 生产环境部署
1. 设置 `DEBUG=False`
2. 配置 `ALLOWED_HOSTS`
3. 使用强密码的 `SECRET_KEY`
4. 配置数据库连接池
5. 设置静态文件服务
6. 配置日志记录
7. 设置定期备份

### Docker部署
```dockerfile
# Dockerfile示例
FROM python:3.9
WORKDIR /app
COPY requirements_django.txt .
RUN pip install -r requirements_django.txt
COPY . .
RUN python manage.py collectstatic --noinput
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## 🐛 常见问题

### 1. 数据库连接错误
- 检查数据库服务是否启动
- 验证数据库用户权限
- 确认数据库配置信息

### 2. 静态文件404
- 运行 `python manage.py collectstatic`
- 检查STATIC_URL和STATIC_ROOT配置
- 确认Web服务器静态文件配置

### 3. 模板错误
- 检查模板语法
- 确认模板文件路径
- 验证上下文变量

## 📝 开发指南

### 添加新功能
1. 创建Django应用：`python manage.py startapp app_name`
2. 定义数据模型
3. 创建视图和URL路由
4. 编写模板文件
5. 配置后台管理
6. 添加测试用例

### 代码规范
- 遵循PEP 8编码规范
- 使用有意义的变量名
- 添加必要的注释
- 保持代码简洁清晰

## 📄 许可证

本项目基于 MIT 许可证开源。

## 📞 联系方式

- 项目维护者：宿迁市科技局
- 邮箱：info@suqian.gov.cn
- 电话：0527-84359000

---

**注意**: 这是一个教育演示项目，请根据实际需求进行修改和完善。