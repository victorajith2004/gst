from django.urls import path
from . import views

urlpatterns = [
    path('', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),

    path('customers/', views.customer_list, name='customers'),
    path('customers/add/', views.create_customer, name='create_customer'),
    path('customers/update/<int:pk>/', views.update_customer, name='update_customer'),
    path('customers/delete/<int:pk>/', views.delete_customer, name='delete_customer'),

    path('invoices/', views.invoice_list, name='invoices'),
    path('invoices/add/', views.create_invoice, name='create_invoice'),
    path('invoices/update/<int:pk>/', views.update_invoice, name='update_invoice'),
    path('invoices/delete/<int:pk>/', views.delete_invoice, name='delete_invoice'),
]
