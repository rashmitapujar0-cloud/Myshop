# Full-Stack E-Commerce Store

A complete, production-ready Full-Stack Simple E-commerce Store built with separate **Frontend** and **Backend** folders.

## Project Structure

```
ecommerce-store/
│
├── frontend/                 # HTML5, CSS3 & Vanilla JavaScript Frontend
│   ├── index.html            # Home page (Hero, Categories, Trending products)
│   ├── products.html         # Catalog page (Search, Category filter, Sorting)
│   ├── product-details.html  # Single product details view & Add to Cart
│   ├── cart.html             # Cart management page
│   ├── checkout.html         # Checkout & Order processing form
│   ├── login.html            # User login page
│   ├── register.html         # User registration page
│   ├── profile.html          # User profile & Order history dashboard
│   ├── css/
│   │   └── style.css         # Modern Vanilla CSS design system
│   ├── js/
│   │   ├── app.js            # Core config, toasts, navbar auth state
│   │   ├── auth.js           # Auth API integration & profile updates
│   │   ├── products.js       # Products API & catalog renderer
│   │   └── cart.js           # Cart API sync & order checkout
│   └── images/
│
└── backend/                  # Python Django REST Framework Backend
    ├── ecommerce/            # Core settings & root routing
    ├── store/                # E-commerce app (Models, Views, Serializers, Admin)
    ├── users/                # Auth app (User Profile, Registration, Login, Tokens)
    ├── templates/
    ├── static/
    ├── media/
    ├── manage.py
    ├── requirements.txt      # Dependencies
    ├── db.sqlite3            # SQLite database with pre-seeded data
    └── README.md
```

---

## Quick Start Guide

### 1. Start the Backend API
Navigate to the `backend/` directory and start the Django REST Framework server:

```bash
cd backend
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver 8000
```

The Django REST API will run at:
- **API Base URL**: `http://127.0.0.1:8000/api/`
- **Django Admin Panel**: `http://127.0.0.1:8000/admin/`

**Demo Credentials Created by `seed_data`:**
- **Admin Superuser**: `admin` / `admin123`
- **Demo Customer**: `demouser` / `demo123`

---

### 2. Launch the Frontend
Open any HTML file in `frontend/` (e.g. `index.html`) directly in your browser or run a simple local web server:

```bash
# Option A: Open directly in browser
double-click frontend/index.html

# Option B: Run standard Python HTTP server (from frontend directory)
cd frontend
python -m http.server 3000
```
Then open `http://127.0.0.1:3000` in your browser.

---

## Features

### Frontend (HTML5, CSS3, Vanilla JavaScript)
- **Modern UI**: Clean typography, glassmorphic header, responsive card layouts, micro-animations, and toasts.
- **Search & Filters**: Search products by keyword, filter by category pills, filter by price range, and sort by price or date.
- **Cart System**: Real-time badge counter, item quantity updates, subtotal calculations, and free shipping progress bar.
- **User Authentication**: Token-based login and registration saved in client `localStorage`.
- **Checkout & Orders**: Multi-step checkout form prefilled with user details and interactive order history tab.

### Backend (Django & Django REST Framework)
- **RESTful API**: Clean REST APIs for products, categories, cart management, user authentication, and orders.
- **Token Authentication**: Secure Token Auth via `rest_framework.authtoken`.
- **CORS Handling**: `django-cors-headers` configured for seamless frontend-backend communication.
- **Django Admin**: Rich admin interface for product inventory, order status updates, and user profile management.
