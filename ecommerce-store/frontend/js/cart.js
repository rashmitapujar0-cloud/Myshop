/**
 * Cart and Checkout management module
 */

function getAuthHeaders() {
  const token = localStorage.getItem('authToken');
  const headers = { 'Content-Type': 'application/json' };
  if (token) {
    headers['Authorization'] = `Token ${token}`;
  }
  return headers;
}

async function fetchCart() {
  try {
    const res = await fetch(`${API_BASE}/store/cart/`, {
      headers: getAuthHeaders()
    });
    if (res.ok) {
      return await res.json();
    }
  } catch (err) {
    console.error('Fetch cart error:', err);
  }
  return { items: [], total_items: 0, total_price: 0 };
}

async function addToCart(productId, quantity = 1) {
  try {
    const res = await fetch(`${API_BASE}/store/cart/`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify({ action: 'add', product_id: productId, quantity })
    });

    const data = await res.json();
    if (res.ok) {
      showToast('Item added to shopping cart!', 'success');
      updateCartBadge(data.total_items);
      return data;
    } else {
      showToast(data.error || 'Could not add item to cart.', 'error');
    }
  } catch (err) {
    console.error('Add to cart error:', err);
    showToast('Failed to connect to cart service.', 'error');
  }
  return null;
}

async function updateCartQuantity(itemId, quantity) {
  try {
    const res = await fetch(`${API_BASE}/store/cart/`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify({ action: 'update', item_id: itemId, quantity })
    });

    const data = await res.json();
    if (res.ok) {
      updateCartBadge(data.total_items);
      if (typeof renderCartPage === 'function') {
        renderCartPage(data);
      }
      return data;
    } else {
      showToast(data.error || 'Failed to update quantity.', 'error');
    }
  } catch (err) {
    console.error('Update quantity error:', err);
  }
  return null;
}

async function removeFromCart(itemId) {
  try {
    const res = await fetch(`${API_BASE}/store/cart/`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify({ action: 'remove', item_id: itemId })
    });

    const data = await res.json();
    if (res.ok) {
      showToast('Item removed from cart.', 'info');
      updateCartBadge(data.total_items);
      if (typeof renderCartPage === 'function') {
        renderCartPage(data);
      }
      return data;
    }
  } catch (err) {
    console.error('Remove item error:', err);
  }
  return null;
}

async function processCheckout(shippingDetails) {
  const token = localStorage.getItem('authToken');
  if (!token) {
    showToast('Please login to place an order.', 'error');
    setTimeout(() => window.location.href = 'login.html', 1000);
    return null;
  }

  try {
    const res = await fetch(`${API_BASE}/store/orders/checkout/`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify(shippingDetails)
    });

    const data = await res.json();
    if (res.ok) {
      showToast('🎉 Order placed successfully!', 'success');
      updateCartBadge(0);
      return data.order;
    } else {
      showToast(data.error || 'Failed to complete order checkout.', 'error');
    }
  } catch (err) {
    console.error('Checkout error:', err);
    showToast('Network error during checkout.', 'error');
  }
  return null;
}

async function fetchUserOrders() {
  const token = localStorage.getItem('authToken');
  if (!token) return [];

  try {
    const res = await fetch(`${API_BASE}/store/orders/`, {
      headers: getAuthHeaders()
    });
    if (res.ok) {
      return await res.json();
    }
  } catch (err) {
    console.error('Fetch orders error:', err);
  }
  return [];
}
