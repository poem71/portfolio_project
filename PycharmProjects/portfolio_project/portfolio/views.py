
from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import Portfolio, PortfolioCategory


class PortfolioListView(ListView):
    model = Portfolio
    template_name = 'portfolio/portfolio_list.html'
    context_object_name = 'portfolios'
    paginate_by = 9

    def get_queryset(self):
        queryset = Portfolio.objects.select_related('category').order_by('-created_date')

        # فیلتر بر اساس دسته‌بندی
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        # جستجو
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) |
                Q(technologies__icontains=q) |
                Q(description__icontains=q)
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = PortfolioCategory.objects.all()
        context['current_category'] = self.request.GET.get('category', '')
        context['search_query'] = self.request.GET.get('q', '')
        return context


class PortfolioDetailView(DetailView):
    model = Portfolio
    template_name = 'portfolio/portfolio_detail.html'
    context_object_name = 'portfolio'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        portfolio = self.get_object()
        related = Portfolio.objects.filter(
            Q(category=portfolio.category) |
            Q(technologies__icontains=portfolio.technologies.split(',')[0])
        ).exclude(id=portfolio.id).select_related('category')[:4]

        context['related_portfolios'] = related
        return context