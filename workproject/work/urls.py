# work/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('guest/', views.guest_page, name='guest_page'),
    path('client/', views.client_page, name='client_page'),
    path('manager/', views.manager_page, name='manager_page'),
    path('dashboard/admin/', views.admin_page, name='admin_page'),
]