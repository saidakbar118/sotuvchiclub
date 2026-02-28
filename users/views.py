"""
Users App - Views
==================
Full authentication: register, login, logout, password change, password reset.
"""

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import (
    AuthenticationForm, PasswordChangeForm,
    PasswordResetForm, SetPasswordForm
)
from django.contrib.auth.tokens import default_token_generator
from django.utils.encoding import force_bytes, force_str
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.contrib.sites.shortcuts import get_current_site


def register_view(request):
    """User registration view."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')

        # Validation
        errors = []
        if not username:
            errors.append("Foydalanuvchi nomi kiritilmadi.")
        elif len(username) < 3:
            errors.append("Foydalanuvchi nomi kamida 3 ta belgidan iborat bo'lishi kerak.")
        elif User.objects.filter(username=username).exists():
            errors.append("Bu foydalanuvchi nomi allaqachon mavjud.")

        if email and User.objects.filter(email=email).exists():
            errors.append("Bu email manzil allaqachon ro'yxatdan o'tgan.")

        if len(password1) < 8:
            errors.append("Parol kamida 8 ta belgidan iborat bo'lishi kerak.")
        elif password1 != password2:
            errors.append("Parollar mos kelmaydi.")

        if errors:
            for error in errors:
                messages.error(request, error)
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name,
            )
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.first_name or user.username}! Hisobingiz muvaffaqiyatli yaratildi.")
            return redirect('home')

    return render(request, 'users/register.html', {'page_title': "Ro'yxatdan o'tish - SotuvchiClub"})


def login_view(request):
    """User login view."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, "Foydalanuvchi nomi va parolni kiriting.")
        else:
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                next_url = request.GET.get('next', '/')
                messages.success(request, f"Xush kelibsiz, {user.first_name or user.username}!")
                return redirect(next_url)
            else:
                messages.error(request, "Foydalanuvchi nomi yoki parol noto'g'ri.")

    return render(request, 'users/login.html', {'page_title': "Kirish - SotuvchiClub"})


def logout_view(request):
    """User logout."""
    if request.user.is_authenticated:
        messages.info(request, "Tizimdan chiqildi.")
    logout(request)
    return redirect('home')


@login_required
def profile_view(request):
    """User profile page."""
    context = {
        'page_title': "Mening profilim - SotuvchiClub",
    }
    return render(request, 'users/profile.html', context)


@login_required
def profile_edit(request):
    """Edit user profile."""
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()

        user = request.user
        user.first_name = first_name
        user.last_name = last_name
        if email:
            user.email = email
        user.save()
        messages.success(request, "Profil muvaffaqiyatli yangilandi.")
        return redirect('users:profile')

    return render(request, 'users/profile_edit.html', {'page_title': "Profilni tahrirlash"})


@login_required
def password_change_view(request):
    """Change password for logged-in user."""
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Keep user logged in
            messages.success(request, "Parol muvaffaqiyatli o'zgartirildi!")
            return redirect('users:profile')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'users/password_change.html', {
        'form': form,
        'page_title': "Parolni o'zgartirish"
    })


def password_reset_request(request):
    """Password reset - request form (enter email)."""
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()

        if not email:
            messages.error(request, "Email manzilingizni kiriting.")
        else:
            users = User.objects.filter(email=email)
            if users.exists():
                for user in users:
                    # Generate reset token
                    token = default_token_generator.make_token(user)
                    uid = urlsafe_base64_encode(force_bytes(user.pk))

                    # Send email (console backend in dev)
                    reset_url = f"{request.scheme}://{request.get_host()}/users/password-reset/{uid}/{token}/"
                    send_mail(
                        subject="SotuvchiClub - Parolni tiklash",
                        message=f"Salom {user.first_name or user.username},\n\nParolingizni tiklash uchun quyidagi havolani bosing:\n{reset_url}\n\nAgar siz bu so'rovni yubormagan bo'lsangiz, ushbu xabarni e'tiborsiz qoldiring.",
                        from_email='noreply@sotuvchiclub.uz',
                        recipient_list=[email],
                        fail_silently=False,
                    )
            # Always show success to prevent email enumeration
            messages.success(request, "Agar bu email bilan hisob mavjud bo'lsa, parolni tiklash havolasi yuborildi.")
            return redirect('users:password_reset_done')

    return render(request, 'users/password_reset.html', {'page_title': "Parolni tiklash"})


def password_reset_done(request):
    """Password reset - email sent confirmation."""
    return render(request, 'users/password_reset_done.html', {'page_title': "Email yuborildi"})


def password_reset_confirm(request, uidb64, token):
    """Password reset - enter new password."""
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, User.DoesNotExist):
        user = None

    if user and default_token_generator.check_token(user, token):
        if request.method == 'POST':
            password1 = request.POST.get('password1', '')
            password2 = request.POST.get('password2', '')

            if len(password1) < 8:
                messages.error(request, "Parol kamida 8 ta belgidan iborat bo'lishi kerak.")
            elif password1 != password2:
                messages.error(request, "Parollar mos kelmaydi.")
            else:
                user.set_password(password1)
                user.save()
                messages.success(request, "Parol muvaffaqiyatli o'zgartirildi! Endi kiring.")
                return redirect('users:login')

        return render(request, 'users/password_reset_confirm.html', {
            'validlink': True,
            'page_title': "Yangi parol o'rnatish"
        })
    else:
        return render(request, 'users/password_reset_confirm.html', {
            'validlink': False,
            'page_title': "Havola muddati o'tgan"
        })
