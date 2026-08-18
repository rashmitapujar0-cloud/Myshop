/**
 * Authentication management module
 */

async function handleLogin(username, password) {
  try {
    const res = await fetch(`${API_BASE}/users/login/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username, password })
    });

    const data = await res.json();
    if (res.ok) {
      localStorage.setItem('authToken', data.token);
      localStorage.setItem('username', data.user.username);
      showToast('Welcome back! Login successful.', 'success');
      setTimeout(() => {
        window.location.href = 'index.html';
      }, 1000);
    } else {
      showToast(data.error || 'Login failed. Please check credentials.', 'error');
    }
  } catch (err) {
    console.error('Login error:', err);
    showToast('Network error during login.', 'error');
  }
}

async function handleRegister(userData) {
  try {
    const res = await fetch(`${API_BASE}/users/register/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userData)
    });

    const data = await res.json();
    if (res.ok) {
      localStorage.setItem('authToken', data.token);
      localStorage.setItem('username', data.user.username);
      showToast('Account created successfully!', 'success');
      setTimeout(() => {
        window.location.href = 'index.html';
      }, 1000);
    } else {
      let errMsg = 'Registration failed.';
      if (typeof data === 'object') {
        const firstKey = Object.keys(data)[0];
        if (Array.isArray(data[firstKey])) {
          errMsg = `${firstKey}: ${data[firstKey][0]}`;
        } else if (typeof data[firstKey] === 'string') {
          errMsg = data[firstKey];
        }
      }
      showToast(errMsg, 'error');
    }
  } catch (err) {
    console.error('Register error:', err);
    showToast('Network error during registration.', 'error');
  }
}

async function handleLogout() {
  const token = localStorage.getItem('authToken');
  if (token) {
    try {
      await fetch(`${API_BASE}/users/logout/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Token ${token}`
        }
      });
    } catch (e) {
      console.warn('Logout endpoint error:', e);
    }
  }
  localStorage.removeItem('authToken');
  localStorage.removeItem('username');
  showToast('Logged out successfully.', 'info');
  setTimeout(() => {
    window.location.href = 'index.html';
  }, 600);
}

async function fetchUserProfile() {
  const token = localStorage.getItem('authToken');
  const isLoginPage = window.location.pathname.endsWith('login.html');

  if (!token) {
    // Only redirect to login if we're not already on the login page
    if (!isLoginPage) {
      window.location.href = 'login.html';
    }
    return null;
  }

  try {
    const res = await fetch(`${API_BASE}/users/profile/`, {
      headers: {
        'Authorization': `Token ${token}`,
        'Content-Type': 'application/json'
      }
    });

    if (res.ok) {
      return await res.json();
    } else {
      localStorage.removeItem('authToken');
      localStorage.removeItem('username');
      // Only redirect if not already on login page to prevent loops
      if (!isLoginPage) {
        window.location.href = 'login.html';
      }
      return null;
    }
  } catch (err) {
    console.error('Fetch profile error:', err);
    // Don't redirect on network errors - the backend might just be down
    return null;
  }
}

async function updateUserProfile(profileData) {
  const token = localStorage.getItem('authToken');
  if (!token) return;

  try {
    const res = await fetch(`${API_BASE}/users/profile/`, {
      method: 'PUT',
      headers: {
        'Authorization': `Token ${token}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(profileData)
    });

    if (res.ok) {
      showToast('Profile updated successfully!', 'success');
    } else {
      showToast('Failed to update profile.', 'error');
    }
  } catch (err) {
    console.error('Update profile error:', err);
    showToast('Error updating profile.', 'error');
  }
}

// Bind auth form listeners if on Auth pages
document.addEventListener('DOMContentLoaded', () => {
  const loginForm = document.getElementById('login-form');
  if (loginForm) {
    loginForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const u = document.getElementById('username-input').value.trim();
      const p = document.getElementById('password-input').value.trim();
      if (u && p) {
        handleLogin(u, p);
      }
    });
  }

  const registerForm = document.getElementById('register-form');
  if (registerForm) {
    registerForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const username = document.getElementById('reg-username').value.trim();
      const email = document.getElementById('reg-email').value.trim();
      const password = document.getElementById('reg-password').value.trim();
      const confirm_password = document.getElementById('reg-confirm-password').value.trim();
      const first_name = document.getElementById('reg-first-name')?.value.trim() || '';
      const last_name = document.getElementById('reg-last-name')?.value.trim() || '';

      if (password !== confirm_password) {
        showToast('Passwords do not match.', 'error');
        return;
      }

      handleRegister({ username, email, password, confirm_password, first_name, last_name });
    });
  }
});
