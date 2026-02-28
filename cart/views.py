"""
Cart App - Views
=================
Session-based shopping cart management.
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from products.models import Product


def get_cart(request):
    """Get cart from session. Cart structure: {product_id: {quantity, price, name}}"""
    return request.session.get('cart', {})


def save_cart(request, cart):
    """Save cart to session."""
    request.session['cart'] = cart
    request.session.modified = True


def cart_detail(request):
    """Show cart page with all items."""
    cart = get_cart(request)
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

    context = {
        'cart_items': cart_items,
        'total': total,
        'page_title': "Savatcha - SotuvchiClub",
    }
    return render(request, 'cart/cart_detail.html', context)


def add_to_cart(request, product_id):
    """Add product to cart or increase quantity."""
    product = get_object_or_404(Product, id=product_id, is_available=True)
    cart = get_cart(request)
    product_id_str = str(product_id)

    quantity = int(request.POST.get('quantity', 1))

    if product_id_str in cart:
        cart[product_id_str]['quantity'] += quantity
    else:
        cart[product_id_str] = {
            'quantity': quantity,
            'price': str(product.price),
            'name': product.name,
        }

    save_cart(request, cart)

    # AJAX response or redirect
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        total_count = sum(item['quantity'] for item in cart.values())
        return JsonResponse({'success': True, 'cart_count': total_count, 'message': f"'{product.name}' savatchaga qo'shildi!"})

    messages.success(request, f"'{product.name}' savatchaga qo'shildi!")
    return redirect('cart:cart_detail')


def remove_from_cart(request, product_id):
    """Remove product from cart."""
    cart = get_cart(request)
    product_id_str = str(product_id)

    if product_id_str in cart:
        del cart[product_id_str]
        save_cart(request, cart)
        messages.success(request, "Mahsulot savatchadan o'chirildi.")

    return redirect('cart:cart_detail')


def update_cart(request, product_id):
    """Update cart item quantity via AJAX."""
    cart = get_cart(request)
    product_id_str = str(product_id)
    quantity = int(request.POST.get('quantity', 1))

    if quantity > 0 and product_id_str in cart:
        cart[product_id_str]['quantity'] = quantity
        save_cart(request, cart)

        # Calculate new subtotal
        try:
            product = Product.objects.get(id=product_id)
            subtotal = float(product.price) * quantity
            total = sum(
                float(Product.objects.get(id=pid).price) * item['quantity']
                for pid, item in cart.items()
            )
            return JsonResponse({
                'success': True,
                'subtotal': f"{subtotal:,.0f}",
                'total': f"{total:,.0f}",
                'cart_count': sum(i['quantity'] for i in cart.values()),
            })
        except Product.DoesNotExist:
            pass

    return JsonResponse({'success': False})


def clear_cart(request):
    """Clear entire cart."""
    request.session['cart'] = {}
    request.session.modified = True
    return redirect('cart:cart_detail')
