from django.urls import path
from crud_api import views 

urlpatterns = [
   path('products/', views.ProductListCreate.as_view(), name='product-list-create'),
   path('products/<int:pk>/', views.ProductDetail.as_view(), name='product-detail'),
]
