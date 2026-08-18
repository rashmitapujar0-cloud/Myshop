# E-Commerce Store Backend (Django REST Framework)

This is the backend API service for the Full-Stack Simple E-Commerce Store, built using Python, Django, and Django REST Framework.

## Features
- **Authentication**: User Registration, Login, Logout, Profile Management with DRF Token Authentication (`rest_framework.authtoken`).
- **Product Catalog**: Categories, Product Search, Category Filter, Sorting, Price Filter, and Stock Tracking.
- **Cart API**: Session and User-aware Cart with Add, Update, Remove, and Clear operations.
- **Orders API**: Multi-item Checkout, Auto stock deduction, Order status tracking, and Admin Order Management.
- **Django Admin**: Custom admin interface with image previews, order status updates, and user profile management.

---

## Setup & Running Instructions

### 1. Requirements
- Python 3.10+
- `pip`

### 2. Installation
Open a terminal in `backend/` directory:

```bash
cd backend
python -m pip install -r requirements.txt
```

### 3. Database Migration
Run database migrations to initialize SQLite tables:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Seed Sample Data
Populate the database with sample categories, products, and default accounts:

```bash
python manage.py seed_data
```

**Default Accounts Created:**
- **Superuser / Admin**: `admin` / `admin123`
- **Demo User**: `demouser` / `demo123`

### 5. Run the Server
Start the Django development server on port 8000:

```bash
python manage.py runserver 8000
```

The API will be available at:
- **API Base**: `http://127.0.0.1:8000/api/`
- **Admin Panel**: `http://127.0.0.1:8000/admin/`

---

## API Endpoints

### Authentication (`/api/users/`)
- `POST /api/users/register/` - Register new user
- `POST /api/users/login/` - User login (returns auth token)
- `POST /api/users/logout/` - Logout (invalidates token)
- `GET /api/users/profile/` - Get profile details (Auth Required)
- `PUT /api/users/profile/` - Update profile details (Auth Required)

### Store (`/api/store/`)
- `GET /api/store/categories/` - List categories
- `GET /api/store/categories/<slug_or_id>/` - Category detail
- `GET /api/store/products/` - List products (`?category=`, `?search=`, `?min_price=`, `?max_price=`, `?ordering=`)
- `GET /api/store/products/<slug_or_id>/` - Product detail
- `GET /api/store/cart/` - View cart
- `POST /api/store/cart/` - Modify cart (`action: "add"|"update"|"remove"|"clear"`)
- `GET /api/store/orders/` - List user orders (Auth Required)
- `POST /api/store/orders/checkout/` - Create order from cart (Auth Required)
- `PATCH /api/store/orders/<id>/update_status/` - Admin update order status
