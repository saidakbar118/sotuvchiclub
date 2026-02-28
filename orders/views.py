"""
Orders App - Views
===================
Checkout and order management views.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from products.models import Product
from cart.views import get_cart, save_cart
from .models import Order, OrderItem


@login_required
def checkout(request):
    """Checkout page - requires login."""
    cart = get_cart(request)

    if not cart:
        messages.warning(request, "Savatchingiz bo'sh. Avval mahsulot qo'shing.")
        return redirect('products:product_list')

    # Build cart items for display
    cart_items = []
    total = 0
    for product_id, item in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            subtotal = product.price * item['quantity']
            total += subtotal
            cart_items.append({
                'product': product,
                'quantity': item['quantity'],
                'subtotal': subtotal,
            })
        except Product.DoesNotExist:
            pass

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        email = request.POST.get('email', '').strip()
        notes = request.POST.get('notes', '').strip()

        # Validate required fields
        errors = []
        if not full_name:
            errors.append("Ism familiyangizni kiriting.")
        if not phone:
            errors.append("Telefon raqamingizni kiriting.")
        if not address:
            errors.append("Manzilingizni kiriting.")

        if errors:
            for error in errors:
                messages.error(request, error)
        else:
            # Create order
            order = Order.objects.create(
                user=request.user,
                full_name=full_name,
                phone=phone,
                address=address,
                email=email or request.user.email,
                notes=notes,
                total_price=total,
            )

            # Create order items
            for product_id, item in cart.items():
                try:
                    product = Product.objects.get(id=product_id)
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        product_name=product.name,
                        price=product.price,
                        quantity=item['quantity'],
                    )
                    # Reduce stock
                    if product.stock >= item['quantity']:
                        product.stock -= item['quantity']
                        product.save()
                except Product.DoesNotExist:
                    pass

            # Clear cart after successful order
            save_cart(request, {})

            return redirect('orders:order_success', order_id=order.id)

    context = {
        'cart_items': cart_items,
        'total': total,
        'user': request.user,
        'page_title': "Buyurtma berish - SotuvchiClub",
    }
    return render(request, 'orders/checkout.html', context)


@login_required
def order_success(request, order_id):
    """Order success confirmation page."""
    order = get_object_or_404(Order, id=order_id, user=request.user)

    context = {
        'order': order,
        'page_title': "Buyurtma muvaffaqiyatli qabul qilindi!",
    }
    return render(request, 'orders/order_success.html', context)


@login_required
def order_history(request):
    """User's order history."""
    orders = Order.objects.filter(user=request.user).prefetch_related('items')

    context = {
        'orders': orders,
        'page_title': "Buyurtmalarim - SotuvchiClub",
    }
    return render(request, 'orders/order_history.html', context)
