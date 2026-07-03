from django.db import models
from django.utils.text import slugify
from django.urls import reverse
from ckeditor.fields import RichTextField


class PortfolioCategory(models.Model):
    """دسته‌بندی نمونه‌کارها."""
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name="اسلاگ")

    class Meta:
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Portfolio(models.Model):
    """مدل نمونه‌کار."""
    title = models.CharField(max_length=200, verbose_name="عنوان")
    slug = models.SlugField(max_length=200, unique=True, blank=True, verbose_name="اسلاگ")
    image = models.ImageField(upload_to='portfolio/', verbose_name="تصویر اصلی")
    description = RichTextField(verbose_name="توضیحات")
    technologies = models.CharField(max_length=500, verbose_name="تکنولوژی‌ها (با کاما جدا کنید)")
    github_url = models.URLField(blank=True, verbose_name="لینک گیت‌هاب")
    live_url = models.URLField(blank=True, verbose_name="لینک نسخه آنلاین")
    is_featured = models.BooleanField(default=False, verbose_name="ویژه")
    category = models.ForeignKey(PortfolioCategory, on_delete=models.SET_NULL, null=True, blank=True,
                                 verbose_name="دسته‌بندی")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_date = models.DateTimeField(auto_now=True, verbose_name="تاریخ بروزرسانی")

    class Meta:
        ordering = ['-created_date']
        verbose_name = "نمونه‌کار"
        verbose_name_plural = "نمونه‌کارها"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('portfolio:detail', kwargs={'slug': self.slug})