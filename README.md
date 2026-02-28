# SotuvchiClub — O'zbek Premium E-Commerce Platform

A professional, modern e-commerce website built with Django for Uzbek users.
Features a Royal Blue & Gold premium design with full authentication, cart, and order management.

---

## 🚀 Quick Setup

### 1. Install requirements
```bash
pip install -r requirements.txt
```

### 2. Run database migrations
```bash
python manage.py migrate
```

### 3. Create admin superuser
```bash
python manage.py createsuperuser
```

### 4. Load sample data (optional)
```bash
python manage.py loaddata sample_data.json
```

### 5. Collect static files (production)
```bash
python manage.py collectstatic
```

### 6. Start development server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

Admin panel: http://127.0.0.1:8000/admin/

---

## 📁 Project Structure

```
sotuvchiclub/
├── manage.py
├── requirements.txt
├── sotuvchiclub/          # Main Django project
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── products/              # Product catalog app
│   ├── models.py          # Product, Category, Review
│   ├── views.py           # Home, list, detail, about, contact
│   ├── urls.py
│   └── admin.py
├── cart/                  # Shopping cart app
│   ├── views.py           # Session-based cart
│   ├── urls.py
│   └── context_processors.py
├── orders/                # Orders & checkout app
│   ├── models.py          # Order, OrderItem
│   ├── views.py           # Checkout, success, history
│   ├── urls.py
│   └── admin.py
├── users/                 # Authentication app
│   ├── views.py           # Register, login, logout, password reset
│   └── urls.py
├── templates/             # All HTML templates
│   ├── base.html          # Main layout
│   ├── home.html
│   ├── about.html
│   ├── contact.html
│   ├── products/
│   ├── cart/
│   ├── orders/
│   ├── users/
│   └── includes/
└── static/
    ├── css/main.css       # Royal Blue & Gold design
    └── js/main.js         # Animations & interactions
```

---

## ✨ Features

- **Premium Royal Design** — Royal Blue + Gold color palette
- **Full Authentication** — Register, Login, Logout, Password Reset
- **Product Catalog** — Categories, search, filters, sorting
- **Shopping Cart** — Session-based, AJAX updates
- **Checkout** — Address form, order confirmation
- **Order History** — Track all orders
- **Admin Panel** — Manage products, categories, orders
- **Responsive** — Mobile, tablet, desktop
- **Animations** — Fade-in, hover effects, scroll animations

---

## 🎨 Design Highlights

- Font: Playfair Display (display) + DM Sans (body)
- Colors: Navy (#0a1628), Royal Blue (#1a3a6b), Gold (#c9a227)
- Smooth CSS animations and transitions
- Sticky navbar with scroll effects
- Floating hero cards

---

## 🔧 Configuration

### Email (for password reset)
In `settings.py`, change EMAIL_BACKEND for production:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your@email.com'
EMAIL_HOST_PASSWORD = 'your-password'
```

### Admin Panel
Add products at: `/admin/products/product/add/`
- Set `is_featured=True` to show on home page
- Set `is_new=True` for "New Arrivals" section
