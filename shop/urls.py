from django.urls import path
from .views import (
    CategoryListCreateView,
    TagListCreateView,
    TagDeleteView,
    ProductListCreateView,
    ProductDetailView,
    ReviewListCreateView,
    ReviewDeleteView,
)

urlpatterns = [
    path('categories/', CategoryListCreateView.as_view(), name='category-list-create'),

    path('tags/', TagListCreateView.as_view(), name='tag-list-create'),
    path('tags/<int:pk>/', TagDeleteView.as_view(), name='tag-delete'),

    path('products/', ProductListCreateView.as_view(), name='product-list-create'),
    path('products/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),

    path('products/<int:product_id>/reviews/', ReviewListCreateView.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', ReviewDeleteView.as_view(), name='review-delete'),
]