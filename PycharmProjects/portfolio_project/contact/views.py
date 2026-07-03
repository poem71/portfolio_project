from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages
from .forms import ContactForm
from .models import ContactMessage


class ContactView(FormView):
    """صفحه تماس با فرم و ذخیره پیام."""
    template_name = 'contact/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact:success')

    def form_valid(self, form):
        # ذخیره پیام در دیتابیس
        form.save()
        messages.success(self.request, "پیام شما با موفقیت ارسال شد. به زودی با شما تماس می‌گیریم.")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "لطفاً خطاهای زیر را اصلاح کنید.")
        return super().form_invalid(form)