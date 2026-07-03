from django.views.generic import ListView, DetailView, CreateView
from django.db.models import Q, Count
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.contrib import messages
from .models import BlogPost, BlogCategory, BlogTag, BlogComment
from .forms import CommentForm


class BlogListView(ListView):
    """نمایش لیست پست‌های وبلاگ با جستجو و فیلتر دسته‌بندی."""
    model = BlogPost
    template_name = 'blog/blog_list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        queryset = BlogPost.objects.filter(status='published').select_related('category', 'author').prefetch_related(
            'tags')

        # فیلتر دسته‌بندی
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        # جستجو
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) |
                Q(content__icontains=q) |
                Q(excerpt__icontains=q)
            )

        return queryset.annotate(comment_count=Count('comments'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = BlogCategory.objects.all()
        context['current_category'] = self.request.GET.get('category', '')
        context['search_query'] = self.request.GET.get('q', '')
        return context


class BlogDetailView(DetailView):
    """نمایش جزئیات یک پست با فرم کامنت و کامنت‌های تأیید شده."""
    model = BlogPost
    template_name = 'blog/blog_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return BlogPost.objects.filter(status='published').select_related('category', 'author').prefetch_related('tags')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.get_object()
        context['comments'] = post.comments.filter(is_approved=True)
        context['comment_form'] = CommentForm()

        # پست‌های مرتبط بر اساس دسته‌بندی
        related = BlogPost.objects.filter(category=post.category, status='published').exclude(id=post.id)[:3]
        context['related_posts'] = related

        return context


class CommentCreateView(CreateView):
    """ثبت کامنت جدید."""
    model = BlogComment
    form_class = CommentForm
    template_name = 'blog/comment_form.html'

    def form_valid(self, form):
        post = get_object_or_404(BlogPost, slug=self.kwargs['slug'], status='published')
        form.instance.post = post
        form.instance.is_approved = False  # نیاز به تأیید مدیر
        messages.success(self.request, "کامنت شما با موفقیت ثبت شد و پس از تأیید نمایش داده می‌شود.")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('blog:detail', kwargs={'slug': self.kwargs['slug']})