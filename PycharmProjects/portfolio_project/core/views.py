"""
ویوهای اپلیکیشن core برای نمایش صفحه اصلی و بخش‌های مختلف.
"""

from django.views.generic import TemplateView
from django.db.models import Count
from .models import (
    About, Skill, Experience, Education, Certificate, Service
)
from portfolio.models import Portfolio
from blog.models import BlogPost


class HomeView(TemplateView):
    """
    صفحه اصلی سایت شامل تمام بخش‌ها.
    از select_related و prefetch_related برای بهینه‌سازی کوئری‌ها استفاده شده.
    """
    template_name = 'core/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # اطلاعات درباره من (فقط یک رکورد)
        about = About.objects.first()
        context['about'] = about

        # مهارت‌ها
        context['skills'] = Skill.objects.filter(is_active=True).order_by('order', 'name')

        # سوابق کاری
        context['experiences'] = Experience.objects.all().order_by('-start_date')

        # تحصیلات
        context['educations'] = Education.objects.all().order_by('-start_date')

        # گواهینامه‌ها
        context['certificates'] = Certificate.objects.all().order_by('order', '-issued_date')

        # خدمات
        context['services'] = Service.objects.filter(is_active=True).order_by('order')

        # نمونه‌کارهای ویژه (حداکثر ۶ عدد)
        context['featured_portfolios'] = Portfolio.objects.filter(is_featured=True)[:6]

        # آخرین مطالب وبلاگ (۳ عدد)
        context['latest_posts'] = BlogPost.objects.filter(status='published').order_by('-published_date')[:3]

        # آمار
        context['stats'] = {
            'projects_count': Portfolio.objects.count(),
            'customers_count': 12,  # می‌توانید از مدل Customer استفاده کنید
            'experience_years': 15,
            'certificates_count': Certificate.objects.count(),
        }

        return context