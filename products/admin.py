"""Products admin configuration."""
from django.contrib import admin
from .models import Product, Category, ProductReview


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'is_available', 'is_featured', 'is_new']
    list_filter = ['is_available', 'is_featured', 'is_new', 'category']
    list_editable = ['price', 'stock', 'is_available', 'is_featured', 'is_new']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('category', 'name', 'slug', 'description')
        }),
        ('Narx va ombor', {
            'fields': ('price', 'old_price', 'stock', 'is_available')
        }),
        ('Rasmlar', {
            'fields': ('image', 'image2', 'image3')
        }),
        ('Sozlamalar', {
            'fields': ('is_featured', 'is_new')
        }),
        ('Vaqt', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'created_at']
    list_filter = ['rating']
