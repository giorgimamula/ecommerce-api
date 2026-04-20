from django.contrib import admin
from .models import Category, Tag, Product, Review

admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Product)
admin.site.register(Review)