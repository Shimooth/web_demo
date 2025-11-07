from django.contrib import admin
from .models import News, NewsCategory, NewsImage


class NewsImageInline(admin.TabularInline):
    """新闻图片内联编辑"""
    model = NewsImage
    extra = 1
    fields = ('image', 'caption', 'order')


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    """新闻管理"""
    list_display = ('title', 'category', 'author', 'is_top', 'is_active', 'view_count', 'publish_date')
    list_filter = ('category', 'is_top', 'is_active', 'publish_date', 'created_at')
    search_fields = ('title', 'content', 'summary', 'author')
    list_editable = ('is_top', 'is_active')
    readonly_fields = ('view_count', 'created_at', 'updated_at')
    date_hierarchy = 'publish_date'
    ordering = ('-is_top', '-publish_date')
    inlines = [NewsImageInline]

    fieldsets = (
        ('基本信息', {
            'fields': ('title', 'slug', 'category', 'author')
        }),
        ('内容', {
            'fields': ('content', 'summary', 'image')
        }),
        ('发布设置', {
            'fields': ('is_top', 'is_active', 'publish_date')
        }),
        ('统计信息', {
            'fields': ('view_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    prepopulated_fields = {'slug': ('title',)}

    def get_queryset(self, request):
        return super().get_queryset(request).select_related()

    class Media:
        css = {
            'all': ('admin/css/news_admin.css',)
        }


@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    """新闻分类管理"""
    list_display = ('name', 'slug', 'description', 'created_at')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(NewsImage)
class NewsImageAdmin(admin.ModelAdmin):
    """新闻图片管理"""
    list_display = ('news', 'caption', 'order')
    list_filter = ('news__category',)
    search_fields = ('news__title', 'caption')
    list_editable = ('order',)