"""
Cart context processor - makes cart count available in all templates.
"""


def cart_count(request):
    """Return cart item count for navbar display."""
    cart = request.session.get('cart', {})
    count = sum(item['quantity'] for item in cart.values())
    return {'cart_count': count}
