from django.db import models
from django.utils import timezone
from ckeditor.fields import RichTextField


class Skill(models.Model):
    """مدل مهارت با درصد و دسته‌بندی."""
    CATEGORY_CHOICES = [
        ('frontend', 'فرانت‌اند'),
        ('backend', 'بک‌اند'),
        ('database', 'دیتابیس'),
        ('devops', 'دووپس'),
        ('design', 'طراحی'),
        ('other', 'سایر'),
    ]

    name = models.CharField(max_length=100, verbose_name="نام مهارت")
    icon = models.CharField(max_length=50, blank=True, help_text="کلاس آیکون (مثلاً bi-code-slash)",
                            verbose_name="آیکون")
    percentage = models.PositiveSmallIntegerField(verbose_name="درصد مهارت (۰-۱۰۰)")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name="دسته‌بندی")
    order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        ordering = ['order', 'name']
        verbose_name = "مهارت"
        verbose_name_plural = "مهارت‌ها"

    def __str__(self):
        return f"{self.name} ({self.percentage}%)"


class Experience(models.Model):
    """مدل سابقه کاری (Timeline)."""
    company = models.CharField(max_length=200, verbose_name="شرکت")
    position = models.CharField(max_length=200, verbose_name="سمت")
    description = RichTextField(verbose_name="توضیحات")
    start_date = models.DateField(verbose_name="تاریخ شروع")
    end_date = models.DateField(null=True, blank=True, verbose_name="تاریخ پایان (در صورت اشتغال فعلی خالی بگذارید)")
    is_current = models.BooleanField(default=False, verbose_name="در حال حاضر مشغول")
    order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش (جدیدتر اول)")

    class Meta:
        ordering = ['-start_date', 'order']
        verbose_name = "سابقه کاری"
        verbose_name_plural = "سوابق کاری"

    def __str__(self):
        return f"{self.position} در {self.company}"


class Education(models.Model):
    """مدل تحصیلات (Timeline)."""
    institution = models.CharField(max_length=200, verbose_name="موسسه آموزشی")
    degree = models.CharField(max_length=200, verbose_name="مدرک تحصیلی")
    field_of_study = models.CharField(max_length=200, verbose_name="رشته تحصیلی")
    description = RichTextField(blank=True, verbose_name="توضیحات")
    start_date = models.DateField(verbose_name="تاریخ شروع")
    end_date = models.DateField(verbose_name="تاریخ پایان")
    order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        ordering = ['-start_date', 'order']
        verbose_name = "تحصیلات"
        verbose_name_plural = "تحصیلات"

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Certificate(models.Model):
    """مدل گواهینامه‌ها (گالری تصاویر)."""
    title = models.CharField(max_length=200, verbose_name="عنوان گواهینامه")
    image = models.ImageField(upload_to='certificates/', verbose_name="تصویر گواهینامه")
    issued_by = models.CharField(max_length=200, verbose_name="صادرکننده")
    issued_date = models.DateField(verbose_name="تاریخ اعطا")
    credential_url = models.URLField(blank=True, verbose_name="لینک اعتبارسنجی")
    order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")

    class Meta:
        ordering = ['order', '-issued_date']
        verbose_name = "گواهینامه"
        verbose_name_plural = "گواهینامه‌ها"

    def __str__(self):
        return self.title


class Service(models.Model):
    """مدل خدمات ارائه‌شده."""
    title = models.CharField(max_length=100, verbose_name="عنوان خدمات")
    description = models.TextField(verbose_name="توضیحات")
    icon = models.CharField(max_length=50, verbose_name="آیکون (کلاس Bootstrap Icons)")
    order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")
    is_active = models.BooleanField(default=True, verbose_name="فعال")

    class Meta:
        ordering = ['order']
        verbose_name = "خدمات"
        verbose_name_plural = "خدمات"

    def __str__(self):
        return self.title


class About(models.Model):
    """مدل اطلاعات درباره من (تک‌رکورد)."""
    full_name = models.CharField(max_length=100, verbose_name="نام کامل")
    title = models.CharField(max_length=100, verbose_name="عنوان شغلی")
    bio = RichTextField(verbose_name="بیوگرافی")
    profile_image = models.ImageField(upload_to='profile/', verbose_name="تصویر پروفایل")
    resume_file = models.FileField(upload_to='resume/', blank=True, verbose_name="فایل رزومه (PDF)")
    email = models.EmailField(verbose_name="ایمیل")
    phone = models.CharField(max_length=20, blank=True, verbose_name="تلفن")
    address = models.CharField(max_length=200, blank=True, verbose_name="آدرس")
    github_url = models.URLField(blank=True, verbose_name="گیت‌هاب")
    linkedin_url = models.URLField(blank=True, verbose_name="لینکدین")
    twitter_url = models.URLField(blank=True, verbose_name="توییتر")
    instagram_url = models.URLField(blank=True, verbose_name="اینستاگرام")
    youtube_url = models.URLField(blank=True, verbose_name="یوتیوب")

    class Meta:
        verbose_name = "درباره من"
        verbose_name_plural = "درباره من"

    def __str__(self):
        return self.full_name

    def save(self, *args, **kwargs):
        # محدودیت به یک رکورد
        if not self.pk and About.objects.exists():
            raise ValueError("تنها یک رکورد درباره من می‌تواند وجود داشته باشد.")
        return super().save(*args, **kwargs)