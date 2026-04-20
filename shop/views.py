from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (
    CreateModelMixin,
    ListModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin
)
from rest_framework.response import Response

from .models import Category, Tag, Product, Review
from .serializers import CategorySerializer, TagSerializer, ProductSerializer, ReviewSerializer


class CategoryListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Category.objects.select_related('parent').all()
    serializer_class = CategorySerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class TagListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class TagDeleteView(GenericAPIView, DestroyModelMixin):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)


class ProductListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Product.objects.select_related('category').prefetch_related('tags').all()
    serializer_class = ProductSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class ProductDetailView(GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Product.objects.select_related('category').prefetch_related('tags', 'reviews').all()
    serializer_class = ProductSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk=pk)

    def put(self, request, pk):
        return self.update(request, pk=pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk=pk)

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)


class ReviewListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        product_id = self.kwargs.get('product_id')
        return Review.objects.select_related('product', 'user').filter(product_id=product_id)

    def get(self, request, product_id):
        return self.list(request)

    def post(self, request, product_id):
        data = request.data.copy()
        data['product'] = product_id
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=201)


class ReviewDeleteView(GenericAPIView, DestroyModelMixin):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)