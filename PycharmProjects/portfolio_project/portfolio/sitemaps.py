from django.contrib.sitemaps import Sitemap
from .models import Portfolio


class PortfolioSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return Portfolio.objects.all()

    def lastmod(self, obj):
        return obj.updated_date