/**
 * SotuvchiClub - Main JavaScript
 * Handles animations, navbar, cart, and interactions
 */

// ── DOM Ready ──────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', function () {
  initNavbar();
  initMobileMenu();
  initScrollAnimations();
  initMessages();
  initAddToCartForms();
});

// ── Navbar: sticky scroll effect ──────────────────────────────
function initNavbar() {
  const navbar = document.getElementById('navbar');
  if (!navbar) return;

  window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
      navbar.classList.add('scrolled');
    } else {
      navbar.classList.remove('scrolled');
    }
  }, { passive: true });
}

// ── Mobile menu toggle ─────────────────────────────────────────
function initMobileMenu() {
  const btn = document.getElementById('mobileMenuBtn');
  const links = document.getElementById('navLinks');
  if (!btn || !links) return;

  btn.addEventListener('click', () => {
    links.classList.toggle('open');
    // Animate hamburger to X
    const spans = btn.querySelectorAll('span');
    if (links.classList.contains('open')) {
      spans[0].style.transform = 'rotate(45deg) translate(5px, 5px)';
      spans[1].style.opacity = '0';
      spans[2].style.transform = 'rotate(-45deg) translate(5px, -5px)';
    } else {
      spans[0].style.transform = '';
      spans[1].style.opacity = '';
      spans[2].style.transform = '';
    }
  });

  // Close on outside click
  document.addEventListener('click', (e) => {
    if (!btn.contains(e.target) && !links.contains(e.target)) {
      links.classList.remove('open');
      const spans = btn.querySelectorAll('span');
      spans[0].style.transform = '';
      spans[1].style.opacity = '';
      spans[2].style.transform = '';
    }
  });
}

// ── Scroll-triggered fade-up animations ───────────────────────
function initScrollAnimations() {
  const fadeElements = document.querySelectorAll('.fade-up');
  if (!fadeElements.length) return;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target); // Once is enough
        }
      });
    },
    {
      threshold: 0.12,
      rootMargin: '0px 0px -40px 0px',
    }
  );

  fadeElements.forEach((el) => observer.observe(el));
}

// ── Auto-dismiss messages after 5 seconds ─────────────────────
function initMessages() {
  const container = document.getElementById('messagesContainer');
  if (!container) return;

  const messages = container.querySelectorAll('.message');
  messages.forEach((msg, index) => {
    setTimeout(() => {
      msg.style.opacity = '0';
      msg.style.transform = 'translateX(100%)';
      msg.style.transition = 'all 0.4s ease';
      setTimeout(() => msg.remove(), 400);
    }, 4000 + index * 500);
  });
}

// ── AJAX Add to Cart from product listing ─────────────────────
function initAddToCartForms() {
  const forms = document.querySelectorAll('.add-cart-form');

  forms.forEach((form) => {
    form.addEventListener('submit', async function (e) {
      e.preventDefault();

      const btn = form.querySelector('.add-cart-btn');
      const originalIcon = btn.innerHTML;

      // Loading state
      btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
      btn.disabled = true;

      try {
        const formData = new FormData(form);
        const response = await fetch(form.action, {
          method: 'POST',
          body: formData,
          headers: { 'X-Requested-With': 'XMLHttpRequest' },
        });

        const data = await response.json();

        if (data.success) {
          // Success animation
          btn.innerHTML = '<i class="fas fa-check"></i>';
          btn.style.background = 'linear-gradient(135deg, #27ae60, #2ecc71)';

          // Update cart badge in navbar
          updateCartBadge(data.cart_count);

          // Show toast notification
          showToast(data.message || "Savatchaga qo'shildi!", 'success');

          setTimeout(() => {
            btn.innerHTML = originalIcon;
            btn.style.background = '';
            btn.disabled = false;
          }, 1500);
        }
      } catch (err) {
        btn.innerHTML = originalIcon;
        btn.disabled = false;
        showToast("Xatolik yuz berdi. Qaytadan urinib ko'ring.", 'error');
      }
    });
  });
}

// ── Update cart badge ──────────────────────────────────────────
function updateCartBadge(count) {
  let badge = document.getElementById('cartBadge');

  if (count > 0) {
    if (!badge) {
      // Create badge if it doesn't exist
      const cartBtn = document.querySelector('.cart-btn');
      if (cartBtn) {
        badge = document.createElement('span');
        badge.id = 'cartBadge';
        badge.className = 'cart-badge';
        cartBtn.appendChild(badge);
      }
    }
    if (badge) {
      badge.textContent = count;
      badge.style.animation = 'none';
      badge.offsetHeight; // Reflow
      badge.style.animation = 'badgePop 0.3s ease';
    }
  } else if (badge) {
    badge.remove();
  }
}

// ── Toast notification ─────────────────────────────────────────
function showToast(message, type = 'info') {
  let container = document.getElementById('messagesContainer');
  if (!container) {
    container = document.createElement('div');
    container.id = 'messagesContainer';
    container.className = 'messages-container';
    document.body.appendChild(container);
  }

  const toast = document.createElement('div');
  const icon = type === 'success' ? 'fa-check-circle' :
               type === 'error' ? 'fa-exclamation-circle' : 'fa-info-circle';
  toast.className = `message message-${type}`;
  toast.innerHTML = `<i class="fas ${icon}"></i> ${message} <button class="message-close" onclick="this.parentElement.remove()">✕</button>`;

  container.appendChild(toast);

  // Auto dismiss
  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(100%)';
    toast.style.transition = 'all 0.4s ease';
    setTimeout(() => toast.remove(), 400);
  }, 3500);
}

// ── Smooth scroll for anchor links ────────────────────────────
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener('click', function (e) {
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});
