from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('blog/', views.BlogPostListView.as_view(), name='post_list'),
    path('blog/<int:pk>/', views.BlogPostDetailView.as_view(), name='post_detail'),
    path('blog/new/', views.BlogPostCreateView.as_view(), name='post_create'),
    path('blog/<int:pk>/edit/', views.BlogPostUpdateView.as_view(), name='post_edit'),
    path('blog/<int:pk>/delete/', views.BlogPostDeleteView.as_view(), name='post_delete'),
]
