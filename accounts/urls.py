from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home),
    path('', views.index, name='index'),
    path('shop/', views.shop, name='shop'),
    path('shop-detail/<int:pk>/', views.shop_detail, name='shop-detail'),
    path('carts/', views.cart, name='cart'),
    path('contact/', views.contact, name='contact'),
    path('checkout/', views.checkout, name='checkout'),
    path('error/', views.error, name='error'),
    path('testimonial/', views.testimonial, name='testimonial'),
    path('blog/', views.blog, name='blog'),
    path('blog-details/', views.blog_details, name='blog-details'),

    path('add_to_cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('view_cart/', views.view_cart, name='view_cart'),
    path('remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout_view/', views.checkout_view, name='checkout_view'),
    
    path('billing_add/', views.billing_add, name='billing_add'),
    path('billing_list/', views.billing_list, name='billing_list'),

    path('testimonials/', views.testimonial_list, name='testimonial_list'),

   
       
    
]