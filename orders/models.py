"""
Orders App - Models
====================
Order and OrderItem models for checkout.
"""

from django.db import models
from django.contrib.auth.models import User
from products.models import Product


class Order(models.Model):
    """Customer order."""

    STATUS_CHOICES = [
        ('pending', "Kutilmoqda"),
        ('confirmed', "Tasdiqlangan"),
        ('processing', "Tayyorlanmoqda"),
        ('shipped', "Yetkazilmoqda"),
        ('delivered', "Yetkazildi"),
        ('cancelled', "Bekor qilindi"),
    ]

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    # Customer info
    full_name = models.CharField(max_length=200, verbose_name="To'liq ism")
    phone = models.CharField(max_length=20, verbose_name="Telefon raqami")
    address = models.TextField(verbose_name="Manzil")
    email = models.EmailField(blank=True, verbose_name="Email")
    notes = models.TextField(blank=True, verbose_name="Qo'shimcha izoh")

    # Order info
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Buyurtma"
        verbose_name_plural = "Buyurtmalar"
        ordering = ['-created_at']

    def __str__(self):
        return f"Buyurtma #{self.id} - {self.full_name}"

    @property
    def status_display_uz(self):
        return dict(self.STATUS_CHOICES).get(self.status, self.status)


class OrderItem(models.Model):
    """Individual item in an order."""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    product_name = models.CharField(max_length=300)  # Store name at time of purchase
    price = models.DecimalField(max_digits=12, decimal_places=2)  # Price at time of purchase
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = "Buyurtma elementi"
        verbose_name_plural = "Buyurtma elementlari"

    def __str__(self):
        return f"{self.product_name} x{self.quantity}"

    @property
    def subtotal(self):
        return self.price * self.quantity
