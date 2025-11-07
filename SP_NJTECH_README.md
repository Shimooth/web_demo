# 南京工业大学国家大学科技园网站复刻

这是对南京工业大学国家大学科技园官网 (https://sp.njtech.edu.cn) 的Django实现版本。

## 项目特点

- ✅ 完整复刻原网站的11个页面结构
- ✅ 保留原网站的设计风格和配色方案
- ✅ 基于Django 4.2框架开发
- ✅ 完善的后台管理系统
- ✅ 响应式设计支持

## 页面列表

1. **首页** (`/`) - 轮播图、新闻列表、服务平台展示
2. **园区概况** (`/park/`) - 园区介绍和概况信息
3. **园区新闻** (`/news/park/`) - 园区动态新闻
4. **创新创业** (`/news/innovation/`) - 创新创业相关内容
5. **企业服务** - 企业服务信息
6. **服务平台** - 各类服务平台展示
7. **离岸创新** - 离岸创新项目
8. **园区党建** (`/news/party/`) - 党建工作动态
9. **政策法规** (`/policy/`) - 政策文件和法规
10. **资料下载** (`/download/`) - 各类资料下载
11. **联系我们** (`/contact/`) - 联系方式和在线留言

## 技术栈

- **后端**: Django 4.2.7
- **数据库**: MySQL 8.0
- **前端**: HTML5 + CSS3 + JavaScript (jQuery)
- **样式**: 自定义CSS (复刻原网站设计)

## 数据模型

### home 应用
- `Banner` - 首页轮播图
- `ParkNews` - 园区新闻(支持多分类)
- `ServicePlatform` - 服务平台

### park 应用
- `ParkOverview` - 园区概况

### policy 应用
- `Policy` - 政策法规

### download 应用
- `DownloadResource` - 下载资源

### contact 应用
- `ContactInfo` - 联系方式
- `Message` - 在线留言

## 安装和使用

### 1. 数据库迁移
```bash
python manage.py makemigrations
python manage.py migrate
```

### 2. 创建管理员账户
```bash
python manage.py createsuperuser
# 或使用脚本
python scripts/create_admin.py
```

### 3. 启动服务器
```bash
python manage.py runserver
```

### 4. 访问网站
- 前台网站: http://127.0.0.1:8000/
- 后台管理: http://127.0.0.1:8000/admin/

## 配置说明

### 颜色方案 (与原网站一致)
- 主色调: `#0a9ec3` (青色)
- 强调色: `#6bb516` (绿色)
- 辅助色: `#9a9a9a` (灰色)

### 布局
- 页面宽度: 1200px 居中
- 导航高度: 51px
- 头部高度: 108px

## 功能特性

### 前台功能
- 轮播图自动播放和手动切换
- 新闻分类浏览和详情查看
- 浏览量统计
- 搜索功能
- 在线留言
- 文件下载

### 后台管理
- 内容管理 (新闻、政策、资源等)
- 轮播图管理
- 服务平台管理
- 留言管理
- 联系方式管理

## 目录结构

```
web_demo/
├── home/              # 首页应用
│   ├── models.py      # Banner, ParkNews, ServicePlatform
│   ├── views.py       # 首页视图
│   ├── urls.py        # URL配置
│   └── admin.py       # 后台管理
├── park/              # 园区概况
├── policy/            # 政策法规
├── download/          # 资料下载
├── contact/           # 联系我们
├── templates/
│   ├── sp_base.html   # SP网站基础模板
│   ├── home/          # 首页模板
│   ├── park/          # 园区模板
│   ├── policy/        # 政策模板
│   ├── download/      # 下载模板
│   └── contact/       # 联系模板
├── static/
│   ├── css/
│   │   └── sp_style.css  # SP网站样式
│   ├── js/
│   │   └── main.js       # 主要JavaScript
│   └── images/          # 图片资源
└── media/              # 用户上传文件
```

## 开发说明

### 添加新闻
1. 登录后台管理系统
2. 进入 "园区新闻" 管理
3. 点击 "添加园区新闻"
4. 填写标题、分类、内容等信息
5. 保存发布

### 添加轮播图
1. 进入 "轮播图" 管理
2. 上传图片 (推荐尺寸: 1920x600)
3. 设置排序和链接
4. 启用并保存

### 管理留言
1. 进入 "留言" 管理
2. 查看用户留言
3. 标记为已读或回复

## 与原网站的区别

1. **技术实现**: 原网站使用传统CMS,本项目使用Django框架
2. **后台管理**: 使用Django Admin,更加现代化和易用
3. **数据存储**: 使用关系型数据库MySQL
4. **可扩展性**: 更容易添加新功能和模块

## 注意事项

1. 需要配置数据库连接信息 (在 `.env` 文件中)
2. 媒体文件需要在生产环境中配置正确的存储
3. 静态文件需要收集: `python manage.py collectstatic`
4. 建议使用虚拟环境运行项目

## 未来改进

- [ ] 添加更多页面的详细实现
- [ ] 完善搜索功能
- [ ] 添加数据导入工具
- [ ] 优化移动端显示
- [ ] 添加缓存机制
- [ ] SEO优化

## 作者

本项目由Claude Code辅助开发完成

## 许可证

MIT License
