from rest_framework import serializers
from rest_framework import status, viewsets
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from django.db.models import Sum, Avg
from django.utils import timezone
from datetime import datetime, timedelta
import random
import string

from .models import UserProfile, MenuItem, Order, OrderItem, Reservation

# ════════════════════════════════════════════════════════
# SERIALIZERS
# ════════════════════════════════════════════════════════

class MenuItemSerializer(serializers.ModelSerializer):
    """Serializer for MenuItem"""
    image = serializers.SerializerMethodField()
    
    class Meta:
        model = MenuItem
        fields = [
            'id', 'name', 'description', 'price', 'category',
            'spicy_level', 'available', 'ingredients', 'image',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def get_image(self, obj):
        """Return absolute URL for image"""
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class OrderItemSerializer(serializers.ModelSerializer):
    """Serializer for OrderItem"""
    menu_item_name = serializers.CharField(source='menu_item.name', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'menu_item', 'menu_item_name', 'quantity', 'price_at_purchase']
        read_only_fields = ['price_at_purchase']


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for Order"""
    items = OrderItemSerializer(many=True, read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'user_email', 'items', 'total_amount',
            'status', 'payment_status', 'delivery_address',
            'special_instructions', 'created_at', 'updated_at'
        ]
        read_only_fields = ['order_number', 'user_email', 'created_at', 'updated_at']


class ReservationSerializer(serializers.ModelSerializer):
    """Serializer for Reservation"""
    date = serializers.DateField(format='%Y-%m-%d')
    time = serializers.TimeField(format='%H:%M')
    
    class Meta:
        model = Reservation
        fields = [
            'id', 'reservation_number', 'name', 'email', 'phone',
            'date', 'time', 'guests', 'occasion', 'special_requests',
            'status', 'created_at'
        ]
        read_only_fields = ['reservation_number', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'is_staff', 'is_superuser']
        read_only_fields = ['id']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration"""
    password = serializers.CharField(write_only=True, min_length=8)
    password_confirm = serializers.CharField(write_only=True, min_length=8)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 'first_name', 'last_name']
    
    def validate(self, data):
        if data['password'] != data.pop('password_confirm'):
            raise serializers.ValidationError({'password': 'Passwords do not match'})
        return data
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        UserProfile.objects.create(user=user)
        return user


class LoginSerializer(serializers.Serializer):
    """Serializer for login"""
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if not user:
            raise serializers.ValidationError('Invalid credentials')
        data['user'] = user
        return data


# ════════════════════════════════════════════════════════
# VIEWSETS
# ════════════════════════════════════════════════════════

class MenuItemViewSet(viewsets.ModelViewSet):
    """ViewSet for Menu Items"""
    queryset = MenuItem.objects.all().order_by('-created_at')
    serializer_class = MenuItemSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['category', 'available']
    search_fields = ['name', 'description', 'ingredients']
    ordering_fields = ['price', 'spicy_level', 'created_at']
    
    def get_queryset(self):
        """Filter by category if provided"""
        queryset = MenuItem.objects.all()
        category = self.request.query_params.get('category')
        if category and category != 'all':
            queryset = queryset.filter(category=category)
        return queryset.order_by('-created_at')
    
    def get_permissions(self):
        """Allow any for list/retrieve, authenticated for create/update/delete"""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [AllowAny]
        return [permission() for permission in permission_classes]
    
    def create(self, request, *args, **kwargs):
        """Create new menu item (admin only)"""
        if not request.user.is_staff:
            return Response(
                {'detail': 'Only staff can create menu items'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Delete menu item (admin only)"""
        if not request.user.is_staff:
            return Response(
                {'detail': 'Only staff can delete menu items'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)


class OrderViewSet(viewsets.ModelViewSet):
    """ViewSet for Orders"""
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        """Return only user's own orders"""
        if self.request.user.is_staff:
            return Order.objects.all()
        return Order.objects.filter(user=self.request.user)
    
    def create(self, request):
        """Create new order"""
        serializer = OrderSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        order_number = f"ORD-{timezone.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"
        
        order = Order.objects.create(
            user=request.user,
            order_number=order_number,
            total_amount=request.data.get('total_amount', 0),
            delivery_address=request.data.get('delivery_address', ''),
            special_instructions=request.data.get('special_instructions', ''),
            transaction_id=request.data.get('transaction_id', '')
        )
        
        serializer = self.get_serializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ReservationViewSet(viewsets.ModelViewSet):
    """ViewSet for Reservations"""
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer
    
    def get_queryset(self):
        """Return user's reservations or all if staff"""
        if self.request.user.is_authenticated and self.request.user.is_staff:
            return Reservation.objects.all()
        if self.request.user.is_authenticated:
            return Reservation.objects.filter(user=self.request.user)
        return Reservation.objects.none()
    
    def get_permissions(self):
        """Allow any for create, authenticated for others"""
        if self.action == 'create':
            permission_classes = [AllowAny]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    def create(self, request):
        """Create new reservation"""
        reservation_number = f"RSV-{timezone.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"
        
        data = request.data.copy()
        data['reservation_number'] = reservation_number
        if request.user.is_authenticated:
            data['user'] = request.user.id
        
        serializer = self.get_serializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# ════════════════════════════════════════════════════════
# API VIEWS
# ════════════════════════════════════════════════════════

@api_view(['POST'])
def register(request):
    """Register new user"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        login(request, user)
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def user_login(request):
    """User login"""
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        login(request, user)
        return Response(UserSerializer(user).data, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def user_logout(request):
    """User logout"""
    logout(request)
    return Response({'detail': 'Successfully logged out'}, status=status.HTTP_200_OK)


@api_view(['GET'])
def current_user(request):
    """Get current authenticated user"""
    if request.user.is_authenticated:
        return Response(UserSerializer(request.user).data, status=status.HTTP_200_OK)
    return Response({'detail': 'Not authenticated'}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['GET'])
def user_stats(request):
    """Get user statistics"""
    if not request.user.is_authenticated:
        return Response({'detail': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
    
    total_orders = Order.objects.filter(user=request.user).count()
    pending_orders = Order.objects.filter(
        user=request.user,
        status__in=['pending', 'confirmed', 'preparing', 'ready']
    ).count()
    total_spent = Order.objects.filter(
        user=request.user,
        payment_status='paid'
    ).aggregate(total=Sum('total_amount'))['total'] or 0
    
    return Response({
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'total_spent': float(total_spent)
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
def menu_statistics(request):
    """Get menu statistics"""
    try:
        total_items = MenuItem.objects.count()
        categories = MenuItem.objects.values('category').distinct().count()
        avg_price = MenuItem.objects.aggregate(avg=Avg('price'))['avg'] or 0
        avg_spice = MenuItem.objects.aggregate(avg=Avg('spicy_level'))['avg'] or 0
        
        category_breakdown = {}
        for item in MenuItem.objects.all():
            category_breakdown[item.category] = category_breakdown.get(item.category, 0) + 1
        
        spice_breakdown = {i: 0 for i in range(1, 6)}
        for item in MenuItem.objects.all():
            spice_breakdown[item.spicy_level] += 1
        
        return Response({
            'total_items': total_items,
            'total_categories': categories,
            'avg_price': float(avg_price),
            'avg_spice_level': float(avg_spice),
            'category_breakdown': category_breakdown,
            'spice_level_breakdown': spice_breakdown
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# AI Chat removed - using local logic instead of Anthropic API
