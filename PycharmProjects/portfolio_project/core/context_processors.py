"""
Context processors برای دسترسی به اطلاعات سایت در تمام قالب‌ها.
"""

from django.conf import settings

def site_settings(request):
    """ارسال تنظیمات پایه سایت به تمام قالب‌ها."""
    return {
        'SITE_NAME': settings.SITE_NAME,
        'SITE_DESCRIPTION': settings.SITE_DESCRIPTION,
        'SITE_URL': settings.SITE_URL,
        'DEBUG': settings.DEBUG,
    }