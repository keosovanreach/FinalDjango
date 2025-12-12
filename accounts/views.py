from django.shortcuts import render 
from django.http import HttpResponse
from .models import *

# Create your views here.
def home(request):
    return render(request, 'Tests/index.html')
def index(request):
    DTproduct = Product.objects.all()   
    DTCategory=Category.objects.all()
    context={
        'ObjDTproduct':DTproduct,
        'ObjDTCategory':DTCategory
        
    }
    return render(request, 'Fruitable/index.html', context)
def shop(request):
    DTproduct = Product.objects.all()
    DTCategory=Category.objects.all()
    context={
        'ObjDTproduct':DTproduct,
        'ObjDTCategory':DTCategory
    }
    return render(request, 'Fruitable/shop.html', context)
def shop_detail(request,pk):
    DTproductDetail = Product.objects.get(id=pk)
    DTProductDetailImage = ProductDetailImage.objects.filter(productID=pk)
    DTProductDetailInfo = ProductDetail.objects.get(productID=pk)
  
   
    context = {
            'ObjDTproductDetail':DTproductDetail,
            'ObjDTProductDetailImage':DTProductDetailImage,
            'ObjDTProductDetailInfo':DTProductDetailInfo,
        
            
        }
    return render(request, 'Fruitable/shop-detail.html', context)
def cart(request):
    return render(request, 'Fruitable/cart.html')
def contact(request):
    return render(request, 'Fruitable/contact.html')
def checkout(request):
    return render(request, 'Fruitable/checkout.html')
def error(request):
    return render(request, 'Fruitable/404.html')
def testimonial(request):
    return render(request, 'Fruitable/testimonial.html')
def blog(request):
    return render(request, 'Fruitable/blog.html')
def blog_details(request):
    return render(request, 'Fruitable/blog-details.html')







