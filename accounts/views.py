from django.shortcuts import render 
from django.http import HttpResponse

# Create your views here.
def home(request):
    return render(request, 'Tests/index.html')
def index(request):
    # DTproducts = Product.objects.all()
    # context={
    #     'ObjDTproducts':DTproduct
    # }

    return render(request, 'Fruitable/index.html')
def shop(request):
    return render(request, 'Fruitable/shop.html')
def shop_detail(request):
    return render(request, 'Fruitable/shop-detail.html')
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






