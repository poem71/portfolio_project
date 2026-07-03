from django.contrib import admin
from django.utils.html import format_html
from .models import BlogCategory, BlogTag, BlogPost, BlogComment


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'slug')


@admin.register(BlogTag)
class BlogTagAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'published_date', 'display_image')
    list_filter = ('status', 'category', 'tags', 'published_date')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    readonly_fields = ('published_date', 'updated_date')
    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('title', 'slug', 'image', 'content', 'excerpt')
        }),
        ('دسته‌بندی و برچسب', {
            'fields': ('category', 'tags')
        }),
        ('نویسنده و وضعیت', {
            'fields': ('author', 'status', 'published_date', 'updated_date')
        }),
    )

    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="60" height="40" style="object-fit:cover;"/>', obj.image.url)
        return "بدون تصویر"

    display_image.short_description = "تصویر"


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'post', 'created_date', 'is_approved')
    list_filter = ('is_approved', 'created_date')
    search_fields = ('name', 'email', 'body')
    actions = ['approve_comments']

    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)

    approve_comments.short_description = "تأیید کامنت‌های انتخاب شده"