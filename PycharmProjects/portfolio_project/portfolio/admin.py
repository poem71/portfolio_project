from django.contrib import admin
from django.utils.html import format_html
from .models import PortfolioCategory, Portfolio


@admin.register(PortfolioCategory)
class PortfolioCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_display = ('name', 'slug')


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_featured', 'display_image', 'created_date')
    list_filter = ('category', 'is_featured', 'created_date')
    search_fields = ('title', 'technologies', 'description')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('-created_date',)
    list_editable = ('is_featured',)
    fieldsets = (
        ('اطلاعات اصلی', {
            'fields': ('title', 'slug', 'image', 'description', 'technologies')
        }),
        ('لینک‌ها', {
            'fields': ('github_url', 'live_url')
        }),
        ('دسته‌بندی و وضعیت', {
            'fields': ('category', 'is_featured')
        }),
    )

    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="60" height="40" style="object-fit:cover;"/>', obj.image.url)
        return "بدون تصویر"

    display_image.short_description = "تصویر"