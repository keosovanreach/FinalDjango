from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home),
    path('', views.index, name='index'),
    path('shop/', views.shop, name='shop'),
    path('shop-detail/<int:pk>/', views.shop_detail, name='shop-detail'),
    path('cart/', views.cart, name='cart'),
    path('contact/', views.contact, name='contact'),
    path('checkout/', views.checkout, name='checkout'),
    path('error/', views.error, name='error'),
    path('testimonial/', views.testimonial, name='testimonial'),
    path('blog/', views.blog, name='blog'),
    path('blog-details/', views.blog_details, name='blog-details'),
   
       
    
]