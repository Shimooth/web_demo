# 快速开始指南

这是南京工业大学科技园网站复刻项目的快速开始指南。

## 前置条件

- ✅ Python 3.8+
- ✅ MySQL 8.0+ (数据库已配置)
- ✅ 虚拟��境已激活
- ✅ 依赖已安装

## 5分钟快速启动

### 1. 确认数据库已迁移

```bash
python manage.py migrate
```

### 2. 创建管理员账户(如果还没有)

```bash
# 方式1: 交互式创建
python manage.py createsuperuser

# 方式2: 使用脚本(如果存在.env配置)
python scripts/create_admin.py
```

### 3. 初始化示例数据(可选)

```bash
python scripts/init_sp_data.py
```

这将创建:
- 6条新闻(园区新闻、通知公告、创新创业、党建)
- 1条园区概况
- 6个服务平台
- 2条政策法规
- 1条联系方式

### 4. 启动开发服务器

```bash
python manage.py runserver
```

### 5. 访问网站

打开浏览器访问:

- **前台首页**: http://127.0.0.1:8000/
- **后台管理**: http://127.0.0.1:8000/admin/

## 页面导航

访问以下URL查看各个页面:

| 页面 | URL |
|------|-----|
| 首页 | http://127.0.0.1:8000/ |
| 园区概况 | http://127.0.0.1:8000/park/ |
| 园区新闻 | http://127.0.0.1:8000/news/park/ |
| 通知公告 | http://127.0.0.1:8000/news/notice/ |
| 创新创业 | http://127.0.0.1:8000/news/innovation/ |
| 园区党建 | http://127.0.0.1:8000/news/party/ |
| 政策法规 | http://127.0.0.1:8000/policy/ |
| 资料下载 | http://127.0.0.1:8000/download/ |
| 联系我们 | http://127.0.0.1:8000/contact/ |

## 后台管理

### 登录后台

1. 访问 http://127.0.0.1:8000/admin/
2. 使用创建的管理员账户登录

### 主要管理功能

#### 1. 轮播图管理 (Home → Banners)
- 点击 "添加轮播图"
- 上传图片(推荐尺寸: 1920x600)
- 设置排序(数字越小越靠前)
- 勾选"是否启用"
- 保存

#### 2. 新闻管理 (Home → Park News)
- 点击 "添加园区新闻"
- 填写标题、选择分类
- 填写内容和摘要
- 可选:上传封面图、设置作者和来源
- 勾选"是否置顶"和"是否发布"
- 保存

#### 3. 服务平台管理 (Home → Service Platforms)
- 添加服务平台名称
- 填写描述
- 上传图标
- 设置链接
- 保存

#### 4. 园区概况管理 (Park → Park Overviews)
- 添加概况标题
- 填写详细内容
- 可选:上传相关图片
- 保存

#### 5. 政策法规管理 (Policy → Policies)
- 填写政策标题
- 选择分类(国家/省/市/园区)
- 填写文件编号和发文部门
- 填写政策内容
- 可选:上传附件
- 保存

#### 6. 留言管理 (Contact → Messages)
- 查看用户留言
- 勾选"是否已读"
- 填写回复内容
- 保存

## 常见任务

### 添加一条置顶新闻

```bash
# 进入后台
http://127.0.0.1:8000/admin/home/parknews/add/

# 填写信息:
标题: 重要通知
分类: 通知公告
内容: 这是一条重要通知...
是否置顶: ✓
是否发布: ✓

# 点击保存
```

### 修改联系方式

```bash
# 进入后台
http://127.0.0.1:8000/admin/contact/contactinfo/

# 点击现有联系方式
# 修改电话、地址、邮箱等信息
# 保存
```

### 查看网站统计

- 新闻浏览量: 在新闻列表页面可以看到
- 文件下载量: 在下载资源列表可以看到
- 留言数量: 在留言管理页面可以看到

## 开发建议

### 添加更多静态文件

1. 将logo图片放到 `static/images/logo.jpg`
2. 将轮播图放到 `media/banners/`
3. 运行 `python manage.py collectstatic` 收集静态文件

### 修改样式

编辑 `static/css/sp_style.css` 文件,修改:
- 颜色方案
- 字体大��
- 布局宽度
- 等等

### 添加新功能

1. 在相应的app中修改 `models.py` 添加字段
2. 运行 `python manage.py makemigrations`
3. 运行 `python manage.py migrate`
4. 在 `admin.py` 中注册新字段
5. 在模板中显示新内容

## 故障排除

### 无法访问网站

```bash
# 检查服务器是否运行
python manage.py runserver

# 检查防火墙设置
# 确保8000端口未被占用
```

### 静态文件404错误

```bash
# 收集静态文件
python manage.py collectstatic

# 确认 settings.py 中静态文件配置正确
```

### 数据库连接错误

```bash
# 检查 .env 文件中的数据库配置
DB_NAME=web_demo
DB_USER=root
DB_PASSWORD=你的密码
DB_HOST=127.0.0.1
DB_PORT=3306

# 测试数据库连接
mysql -u root -p
USE web_demo;
SHOW TABLES;
```

## 下一步

1. **完善内容**
   - 在后台添加更多真实内容
   - 上传实际的图片和文件

2. **测试功能**
   - 测试所有页面链接
   - 测试表单提交
   - 测试文件上传下载

3. **优化性能**
   - 启用缓存
   - 优化数据库查询
   - 压��静态文件

4. **部署上线**
   - 配置生产环境设置
   - 设置Nginx/Apache
   - 配置HTTPS证书

## 需要帮助?

- 查看 `SP_NJTECH_README.md` 了解详细文档
- 查看 `PROJECT_SUMMARY.md` 了解项目架构
- 查看Django官方文档: https://docs.djangoproject.com/

---

**祝你使用愉快! 🎉**
