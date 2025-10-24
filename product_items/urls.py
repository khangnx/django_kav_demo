
from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_items_list, name='product_items_list'),
    path('create/', views.product_item_create, name='product_item_create'),
    path('update/<int:pk>/', views.product_item_update, name='product_item_update'),
    path('delete/<int:pk>/', views.product_item_delete, name='product_item_delete'),
]
