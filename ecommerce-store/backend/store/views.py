from rest_framework import viewsets, permissions, status, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db.models import Q
from django.shortcuts import get_object_or_404
from .models import Category, Product, Cart, CartItem, Order, OrderItem
from .serializers import (
    CategorySerializer, ProductSerializer, CartSerializer,
    CartItemSerializer, OrderSerializer, OrderStatusUpdateSerializer
)

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'

    def get_object(self):
        queryset = self.get_queryset()
        lookup = self.kwargs.get(self.lookup_field)
        if lookup.isdigit():
            return get_object_or_404(queryset, pk=int(lookup))
        return get_object_or_404(queryset, slug=lookup)


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True)
        
        # Category filter (by id or slug)
        category_param = self.request.query_params.get('category', None)
        if category_param:
            if category_param.isdigit():
                queryset = queryset.filter(category_id=category_param)
            else:
                queryset = queryset.filter(category__slug=category_param)

        # Search filter (by name or description)
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) | Q(description__icontains=search)
            )

        # Min / Max price filter
        min_price = self.request.query_params.get('min_price', None)
        max_price = self.request.query_params.get('max_price', None)
        if min_price:
            try:
                queryset = queryset.filter(price__gte=float(min_price))
            except ValueError:
                pass
        if max_price:
            try:
                queryset = queryset.filter(price__lte=float(max_price))
            except ValueError:
                pass

        # Ordering
        ordering = self.request.query_params.get('ordering', None)
        if ordering == 'price_asc':
            queryset = queryset.order_by('price')
        elif ordering == 'price_desc':
            queryset = queryset.order_by('-price')
        elif ordering == 'newest':
            queryset = queryset.order_by('-created_at')
        elif ordering == 'name':
            queryset = queryset.order_by('name')

        return queryset

    def get_object(self):
        queryset = self.get_queryset()
        lookup = self.kwargs.get(self.lookup_field)
        if lookup.isdigit():
            return get_object_or_404(queryset, pk=int(lookup))
        return get_object_or_404(queryset, slug=lookup)


def _get_or_create_cart(request):
    """Utility helper to locate or create a cart for authenticated or session user."""
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
    else:
        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key
        cart, _ = Cart.objects.get_or_create(session_key=session_key)
    return cart


class CartView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        cart = _get_or_create_cart(request)
        serializer = CartSerializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        """Dispatches cart actions based on action parameter or sub-endpoint logic."""
        action_name = request.data.get('action', 'add')
        cart = _get_or_create_cart(request)

        if action_name == 'add':
            product_id = request.data.get('product_id')
            quantity = int(request.data.get('quantity', 1))

            if not product_id:
                return Response({'error': 'product_id is required.'}, status=status.HTTP_400_BAD_REQUEST)

            product = get_object_or_404(Product, pk=product_id, is_active=True)

            if quantity > product.stock:
                return Response(
                    {'error': f'Only {product.stock} items available in stock.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            item, created = CartItem.objects.get_or_create(cart=cart, product=product)
            if not created:
                new_qty = item.quantity + quantity
                if new_qty > product.stock:
                    return Response(
                        {'error': f'Cannot add more. Max stock available: {product.stock}'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                item.quantity = new_qty
            else:
                item.quantity = quantity
            item.save()

            return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)

        elif action_name == 'update':
            item_id = request.data.get('item_id')
            quantity = int(request.data.get('quantity', 1))

            item = get_object_or_404(CartItem, pk=item_id, cart=cart)
            if quantity <= 0:
                item.delete()
            else:
                if quantity > item.product.stock:
                    return Response(
                        {'error': f'Only {item.product.stock} units available.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                item.quantity = quantity
                item.save()

            return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)

        elif action_name == 'remove':
            item_id = request.data.get('item_id')
            item = get_object_or_404(CartItem, pk=item_id, cart=cart)
            item.delete()
            return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)

        elif action_name == 'clear':
            cart.items.all().delete()
            return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)

        return Response({'error': 'Invalid action.'}, status=status.HTTP_400_BAD_REQUEST)


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Order.objects.all()
        return Order.objects.filter(user=user)

    @action(detail=False, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def checkout(self, request):
        user = request.user
        cart = _get_or_create_cart(request)

        if not cart.items.exists():
            return Response({'error': 'Your cart is empty.'}, status=status.HTTP_400_BAD_REQUEST)

        # Validate Stock for all cart items
        for item in cart.items.all():
            if item.quantity > item.product.stock:
                return Response(
                    {'error': f'Insufficient stock for "{item.product.name}". Available: {item.product.stock}'},
                    status=status.HTTP_400_BAD_REQUEST
                )

        data = request.data
        first_name = data.get('first_name') or user.first_name or user.username
        last_name = data.get('last_name') or user.last_name or ''
        email = data.get('email') or user.email
        phone = data.get('phone', '')
        address = data.get('address')
        city = data.get('city')
        state = data.get('state')
        zip_code = data.get('zip_code')
        payment_method = data.get('payment_method', 'Credit Card')

        if not (first_name and email and address and city and state and zip_code):
            return Response(
                {'error': 'Please fill in all required shipping fields.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        total_amount = cart.total_price

        # Create Order
        order = Order.objects.create(
            user=user,
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            address=address,
            city=city,
            state=state,
            zip_code=zip_code,
            payment_method=payment_method,
            total_amount=total_amount,
            status='Pending'
        )

        # Create Order Items & reduce stock
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                product_name=item.product.name,
                price=item.product.price,
                quantity=item.quantity
            )
            item.product.stock -= item.quantity
            item.product.save()

        # Clear cart after checkout
        cart.items.all().delete()

        serializer = OrderSerializer(order)
        return Response({
            'message': 'Order created successfully.',
            'order': serializer.data
        }, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['patch'], permission_classes=[permissions.IsAdminUser])
    def update_status(self, request, pk=None):
        order = self.get_object()
        serializer = OrderStatusUpdateSerializer(order, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(OrderSerializer(order).data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
