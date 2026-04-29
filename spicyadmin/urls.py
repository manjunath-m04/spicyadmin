from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'menu', views.MenuItemViewSet, basename='menu')
router.register(r'orders', views.OrderViewSet, basename='orders')
router.register(r'reservations', views.ReservationViewSet, basename='reservations')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('current-user/', views.current_user, name='current_user'),
    path('user-stats/', views.user_stats, name='user_stats'),
    path('menu-stats/', views.menu_statistics, name='menu_stats'),
]