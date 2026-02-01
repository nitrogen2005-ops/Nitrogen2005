from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('device_list/', views.device_list, name='device_list'),
    path('', views.landing_page, name='landing_page'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('buy/<uuid:device_id>/', views.buy_device, name='buy_device'),
    path('toggle/<uuid:user_device_id>/', views.toggle_device, name='toggle_device'),
]