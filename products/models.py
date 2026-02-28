"""
Products App - Models
======================
Defines the Product and Category database models.
"""

from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    """Product category model."""
    name = models.CharField(max_length=200, verbose_name="Kategoriya nomi")
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(blank=True, verbose_name="Tavsif")
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['name']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # Auto-generate slug from name
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Product(models.Model):
    """Main product model."""
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products',
        verbose_name="Kategoriya"
    )
    name = models.CharField(max_length=300, verbose_name="Mahsulot nomi")
    slug = models.SlugField(max_length=300, unique=True)
    description = models.TextField(verbose_name="Tavsif")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Narx (so'm)")
    old_price = models.DecimalField(
        max_digits=12, decimal_places=2,
        null=True, blank=True,
        verbose_name="Eski narx (so'm)"
    )
    image = models.ImageField(upload_to='products/', verbose_name="Rasm")
    image2 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Rasm 2")
    image3 = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Rasm 3")
    stock = models.PositiveIntegerField(default=0, verbose_name="Ombor miqdori")
    is_available = models.BooleanField(default=True, verbose_name="Mavjud")
    is_featured = models.BooleanField(default=False, verbose_name="Tavsiya etilgan")
    is_new = models.BooleanField(default=False, verbose_name="Yangi")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # Auto-generate slug from name
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @property
    def discount_percent(self):
        """Calculate discount percentage if old_price exists."""
        if self.old_price and self.old_price > self.price:
            discount = ((self.old_price - self.price) / self.old_price) * 100
            return int(discount)
        return None

    @property
    def is_in_stock(self):
        """Check if product is in stock."""
        return self.stock > 0


class ProductReview(models.Model):
    """Customer reviews for products."""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField(verbose_name="Sharh")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Sharh"
        verbose_name_plural = "Sharhlar"
        unique_together = ('product', 'user')

    def __str__(self):
        return f"{self.user.username} - {self.product.name} ({self.rating}/5)"
