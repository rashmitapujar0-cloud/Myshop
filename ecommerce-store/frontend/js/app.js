const API_BASE = 'http://127.0.0.1:8000/api';

/**
 * Fetch with a timeout to prevent infinite loading spinners.
 * Rejects after `ms` milliseconds with a meaningful error.
 */
function fetchWithTimeout(url, options = {}, ms = 10000) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), ms);
  return fetch(url, { ...options, signal: controller.signal })
    .finally(() => clearTimeout(timer));
}

/**
 * Toast notification utility
 */
function showToast(message, type = 'info') {
  let container = document.getElementById('toast-container');
  if (!container) {
    container = document.createElement('div');
    container.id = 'toast-container';
    document.body.appendChild(container);
  }

  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.innerHTML = `
    <span>${message}</span>
    <button onclick="this.parentElement.remove()" style="color:white; margin-left: 10px; font-weight:bold;">&times;</button>
  `;

  container.appendChild(toast);
  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transition = 'opacity 0.3s ease';
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

/**
 * Update cart badge counter in header
 */
function updateCartBadge(count) {
  const badge = document.getElementById('cart-count-badge');
  if (badge) {
    badge.textContent = count || 0;
    badge.style.display = count > 0 ? 'flex' : 'none';
  }
}

/**
 * Fetch current cart from API and update navbar badge
 */
async function refreshCartBadge() {
  try {
    const token = localStorage.getItem('authToken');
    const headers = { 'Content-Type': 'application/json' };
    if (token) {
      headers['Authorization'] = `Token ${token}`;
    }

    const res = await fetchWithTimeout(`${API_BASE}/store/cart/`, { headers });
    if (res.ok) {
      const data = await res.json();
      updateCartBadge(data.total_items || 0);
    }
  } catch (err) {
    // Silently fail — cart badge is non-critical
    console.warn('Cart badge update skipped:', err.message);
  }
}

/**
 * Render dynamic user authentication state in navbar
 */
function updateNavbarAuth() {
  const authNav = document.getElementById('nav-auth-container');
  if (!authNav) return;

  const token = localStorage.getItem('authToken');
  const username = localStorage.getItem('username');

  if (token && username) {
    authNav.innerHTML = `
      <div style="display: flex; align-items: center; gap: 0.75rem;">
        <a href="profile.html" class="nav-link" style="display: flex; align-items: center; gap: 0.4rem; font-weight: 700;">
          <i class="fas fa-user-circle" style="font-size: 1.1rem; color: var(--primary);"></i>
          <span>${username}</span>
        </a>
        <button id="logout-nav-btn" class="nav-link" style="color: #ef4444; border:none;">
          <i class="fas fa-sign-out-alt"></i> Logout
        </button>
      </div>
    `;

    document.getElementById('logout-nav-btn')?.addEventListener('click', () => {
      if (typeof handleLogout === 'function') {
        handleLogout();
      } else {
        localStorage.removeItem('authToken');
        localStorage.removeItem('username');
        showToast('Logged out successfully', 'info');
        setTimeout(() => window.location.href = 'index.html', 800);
      }
    });
  } else {
    authNav.innerHTML = `
      <a href="login.html" class="nav-link">Login</a>
      <a href="register.html" class="btn btn-primary" style="padding: 0.5rem 1.2rem; font-size: 0.88rem;">Register</a>
    `;
  }
}

/**
 * Global search form handler in navbar
 */
function initSearchForm() {
  const searchForm = document.getElementById('nav-search-form');
  const searchInput = document.getElementById('nav-search-input');
  if (searchForm && searchInput) {
    searchForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const query = searchInput.value.trim();
      if (query) {
        window.location.href = `products.html?search=${encodeURIComponent(query)}`;
      }
    });
  }
}

document.addEventListener('DOMContentLoaded', () => {
  updateNavbarAuth();
  refreshCartBadge();
  initSearchForm();
});
