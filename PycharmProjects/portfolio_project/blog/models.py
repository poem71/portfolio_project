from django.db import models
from django.utils.text import slugify
from django.urls import reverse
from django.contrib.auth import get_user_model
from ckeditor.fields import RichTextField

User = get_user_model()


class BlogCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="نام دسته‌بندی")
    slug = models.SlugField(max_length=100, unique=True, blank=True, verbose_name="اسلاگ")

    class Meta:
        verbose_name = "دسته‌بندی وبلاگ"
        verbose_name_plural = "دسته‌بندی‌های وبلاگ"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class BlogTag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="برچسب")

    class Meta:
        verbose_name = "برچسب"
        verbose_name_plural = "برچسب‌ها"

    def __str__(self):
        return self.name


class BlogPost(models.Model):
    STATUS_CHOICES = (
        ('draft', 'پیش‌نویس'),
        ('published', 'منتشر شده'),
        ('archived', 'بایگانی'),
    )

    title = models.CharField(max_length=250, verbose_name="عنوان")
    slug = models.SlugField(max_length=250, unique=True, blank=True, verbose_name="اسلاگ")
    image = models.ImageField(upload_to='blog/', verbose_name="تصویر شاخص")
    content = RichTextField(verbose_name="متن")
    excerpt = models.TextField(max_length=300, blank=True, verbose_name="خلاصه")
    category = models.ForeignKey(BlogCategory, on_delete=models.SET_NULL, null=True, blank=True,
                                 verbose_name="دسته‌بندی")
    tags = models.ManyToManyField(BlogTag, blank=True, verbose_name="برچسب‌ها")
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="نویسنده")
    published_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ انتشار")
    updated_date = models.DateTimeField(auto_now=True, verbose_name="تاریخ بروزرسانی")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft', verbose_name="وضعیت")

    class Meta:
        ordering = ['-published_date']
        verbose_name = "پست وبلاگ"
        verbose_name_plural = "پست‌های وبلاگ"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if not self.excerpt and self.content:
            # ایجاد خلاصه از ۱۵۰ کاراکتر اول متن
            self.excerpt = self.content[:150] + '...'
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:detail', kwargs={'slug': self.slug})


class BlogComment(models.Model):
    """کامنت‌های وبلاگ."""
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='comments', verbose_name="پست")
    name = models.CharField(max_length=100, verbose_name="نام")
    email = models.EmailField(verbose_name="ایمیل")
    body = models.TextField(verbose_name="متن کامنت")
    created_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    is_approved = models.BooleanField(default=False, verbose_name="تأیید شده")

    class Meta:
        ordering = ['-created_date']
        verbose_name = "کامنت"
        verbose_name_plural = "کامنت‌ها"

    def __str__(self):
        return f"کامنت از {self.name} روی {self.post.title}"