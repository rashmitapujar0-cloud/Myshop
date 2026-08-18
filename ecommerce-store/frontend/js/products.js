/**
 * Products & Catalog management module
 */

async function fetchCategories() {
  try {
    const res = await fetchWithTimeout(`${API_BASE}/store/categories/`);
    if (res.ok) {
      return await res.json();
    }
  } catch (err) {
    console.error('Fetch categories failed:', err.message);
  }
  return [];
}

async function fetchProducts(filters = {}) {
  try {
    const params = new URLSearchParams();
    if (filters.category) params.append('category', filters.category);
    if (filters.search) params.append('search', filters.search);
    if (filters.min_price) params.append('min_price', filters.min_price);
    if (filters.max_price) params.append('max_price', filters.max_price);
    if (filters.ordering) params.append('ordering', filters.ordering);

    const url = `${API_BASE}/store/products/?${params.toString()}`;
    const res = await fetchWithTimeout(url);
    if (res.ok) {
      const data = await res.json();
      // Handle both plain array and paginated { results: [...] } response shapes
      return Array.isArray(data) ? data : (data.results || []);
    }
  } catch (err) {
    console.error('Fetch products failed:', err.message);
  }
  return [];
}

async function fetchProductDetails(slugOrId) {
  try {
    const res = await fetchWithTimeout(`${API_BASE}/store/products/${slugOrId}/`);
    if (res.ok) {
      return await res.json();
    }
  } catch (err) {
    console.error('Fetch product detail failed:', err.message);
  }
  return null;
}

function renderProductCard(product) {
  const imageSrc = product.image_url_display || 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&auto=format&fit=crop&q=80';
  return `
    <div class="product-card">
      <div class="product-img-wrapper">
        <img src="${imageSrc}" alt="${product.name}" class="product-img" loading="lazy" onerror="this.src='https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&auto=format&fit=crop&q=80'">
        <span class="product-tag">${product.category_name || 'Item'}</span>
      </div>
      <div class="product-body">
        <div class="product-category">${product.category_name || ''}</div>
        <h3 class="product-name">
          <a href="product-details.html?id=${product.slug}">${product.name}</a>
        </h3>
        <p class="product-desc">${product.description}</p>
        <div class="product-footer">
          <div class="product-price">₹${parseFloat(product.price).toFixed(2)}</div>
          <button class="add-cart-btn" onclick="quickAddToCart(${product.id}, event)">
            <i class="fas fa-shopping-bag"></i> Add
          </button>
        </div>
      </div>
    </div>
  `;
}

async function quickAddToCart(productId, event) {
  if (event) event.stopPropagation();
  if (typeof addToCart === 'function') {
    await addToCart(productId, 1);
  } else {
    showToast('Cart system initializing...', 'info');
  }
}

