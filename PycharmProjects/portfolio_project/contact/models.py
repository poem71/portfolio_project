from django.db import models


class ContactMessage(models.Model):
    """مدل پیام‌های تماس."""
    name = models.CharField(max_length=100, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    subject = models.CharField(max_length=200, verbose_name="موضوع")
    message = models.TextField(verbose_name="پیام")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    is_read = models.BooleanField(default=False, verbose_name="خوانده شده")

    class Meta:
        ordering = ['-created_date']
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"

    def __str__(self):
        return f"پیام از {self.name} - {self.subject}"