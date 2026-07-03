from django.contrib import admin
from django.utils.html import format_html
from .models import Skill, Experience, Education, Certificate, Service, About


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'percentage', 'category', 'order', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name',)
    ordering = ('order',)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('company', 'position', 'start_date', 'end_date', 'is_current')
    list_filter = ('is_current',)
    search_fields = ('company', 'position')
    ordering = ('-start_date',)
    filter_horizontal = ()


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('institution', 'degree', 'field_of_study', 'start_date', 'end_date')
    search_fields = ('institution', 'degree')
    ordering = ('-start_date',)


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('title', 'issued_by', 'issued_date', 'display_image')
    search_fields = ('title', 'issued_by')
    list_filter = ('issued_date',)
    ordering = ('-issued_date',)

    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit:cover;"/>', obj.image.url)
        return "بدون تصویر"

    display_image.short_description = "تصویر"


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title',)


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'title', 'email', 'phone')
    fieldsets = (
        ('اطلاعات شخصی', {
            'fields': ('full_name', 'title', 'bio', 'profile_image', 'resume_file')
        }),
        ('اطلاعات تماس', {
            'fields': ('email', 'phone', 'address')
        }),
        ('شبکه‌های اجتماعی', {
            'fields': ('github_url', 'linkedin_url', 'twitter_url', 'instagram_url', 'youtube_url'),
            'classes': ('collapse',)
        }),
    )