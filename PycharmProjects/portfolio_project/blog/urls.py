from django.urls import path
from .views import BlogListView, BlogDetailView, CommentCreateView

app_name = 'blog'

urlpatterns = [
    path('', BlogListView.as_view(), name='list'),
    path('<slug:slug>/', BlogDetailView.as_view(), name='detail'),
    path('<slug:slug>/comment/', CommentCreateView.as_view(), name='add_comment'),
]