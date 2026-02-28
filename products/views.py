"""
Products App - Views
======================
Handles home page, product listing, and product detail views.
"""

from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Product, Category


def home(request):
    """Home page view - shows featured products and categories."""
    featured_products = Product.objects.filter(
        is_featured=True, is_available=True
    ).select_related('category')[:8]

    new_products = Product.objects.filter(
        is_new=True, is_available=True
    ).select_related('category')[:8]

    categories = Category.objects.all()[:6]

    context = {
        'featured_products': featured_products,
        'new_products': new_products,
        'categories': categories,
        'page_title': "SotuvchiClub - Eng yaxshi mahsulotlar",
    }
    return render(request, 'home.html', context)


def product_list(request):
    """Products listing page with search and filter."""
    products = Product.objects.filter(is_available=True).select_related('category')
    categories = Category.objects.all()

    # Search functionality
    query = request.GET.get('q', '')
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    # Category filter
    category_slug = request.GET.get('category', '')
    current_category = None
    if category_slug:
        current_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=current_category)

    # Sorting
    sort = request.GET.get('sort', 'newest')
    if sort == 'price_low':
        products = products.order_by('price')
    elif sort == 'price_high':
        products = products.order_by('-price')
    elif sort == 'newest':
        products = products.order_by('-created_at')

    context = {
        'products': products,
        'categories': categories,
        'current_category': current_category,
        'query': query,
        'sort': sort,
        'page_title': "Barcha mahsulotlar - SotuvchiClub",
    }
    return render(request, 'products/product_list.html', context)


def product_detail(request, slug):
    """Product detail page."""
    product = get_object_or_404(Product, slug=slug, is_available=True)
    related_products = Product.objects.filter(
        category=product.category,
        is_available=True
    ).exclude(id=product.id)[:4]

    reviews = product.reviews.all().select_related('user')

    context = {
        'product': product,
        'related_products': related_products,
        'reviews': reviews,
        'page_title': f"{product.name} - SotuvchiClub",
    }
    return render(request, 'products/product_detail.html', context)


def about(request):
    """About page."""
    context = {
        'page_title': "Biz haqimizda - SotuvchiClub",
    }
    return render(request, 'about.html', context)


def contact(request):
    """Contact page with form."""
    from django.core.mail import send_mail
    from django.contrib import messages

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        message = request.POST.get('message', '').strip()

        if name and (email or phone) and message:
            # In production, this would send an email
            try:
                send_mail(
                    subject=f"SotuvchiClub - Xabar: {name}",
                    message=f"Ism: {name}\nEmail: {email}\nTelefon: {phone}\n\nXabar:\n{message}",
                    from_email=email or 'noreply@sotuvchiclub.uz',
                    recipient_list=['admin@sotuvchiclub.uz'],
                    fail_silently=True,
                )
            except Exception:
                pass
            messages.success(request, "Xabaringiz muvaffaqiyatli yuborildi! Tez orada siz bilan bog'lanamiz.")
        else:
            messages.error(request, "Iltimos, barcha majburiy maydonlarni to'ldiring.")

    context = {
        'page_title': "Biz bilan bog'laning - SotuvchiClub",
    }
    return render(request, 'contact.html', context)
