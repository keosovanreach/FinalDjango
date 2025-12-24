from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import *

# Create your views here.
def home(request):
    return render(request, 'Tests/index.html')
def index(request):
    DTproduct = Product.objects.all()   
    DTCategory=Category.objects.all()
    testimonials = Testimonial.objects.all()
    images = Image.objects.all()
    image_types = ImageType.objects.all()
    context={
        'ObjDTproduct':DTproduct,
        'ObjDTCategory':DTCategory,
        'testimonials': testimonials,
        'images':images,
        'image_types':image_types
        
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


def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    print("Before adding:", cart)

    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
        cart[str(product_id)]['total'] = cart[str(product_id)]['quantity'] * cart[str(product_id)]['price']
    else:
        product = Product.objects.get(id=product_id)
        cart[str(product_id)] = {
            'productName': product.productName,
            'price': float(product.price),
            'quantity': 1,
            'total': float(product.price) * 1,
            'image': product.productImage.url if product.productImage else ''
        }

    print("After adding:", cart)
    request.session['cart'] = cart
    return redirect('view_cart')


def view_cart(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['price'] * item['quantity'] for item in cart.values())
    return render(request, 'Fruitable/cart.html', {'cart': cart, 'total_price': total_price})


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('view_cart')

def checkout_view(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['total'] for item in cart.values())

    return render(request, 'Fruitable/checkout.html', {
        'cart': cart,
        'total_price': total_price,
    })


def cart(request):
    return render(request, 'Fruitable/cart.html')
def contact(request):
    return render(request, 'Fruitable/contact.html')
def checkout(request):
    return render(request, 'Fruitable/checkout.html')
def error(request):
    return render(request, 'Fruitable/404.html')
def testimonial(request):
    testimonials = Testimonial.objects.all()
    context={
        'testimonials': testimonials
        
    }
    return render(request, 'Fruitable/testimonial.html',context)
def blog(request):
    DTproduct = Product.objects.all()
    testimonials = Testimonial.objects.all()
    context={
        'ObjDTproduct':DTproduct,
        'testimonials': testimonials
        
    }
    return render(request, 'Fruitable/blog.html',context)
def blog_details(request):
    DTproduct = Product.objects.all()
    context={
        'ObjDTproduct':DTproduct,
  
    }
    return render(request, 'Fruitable/blog-details.html',context)



def billing_add(request):
    cart = request.session.get('cart', {})
    total_price = sum(item['total'] for item in cart.values())

    if request.method == "POST":
        data = request.POST
        qr_image = request.FILES.get('qr_code_image')

        billing = BillingDetail(
            first_name=data['first_name'],
            last_name=data['last_name'],
            country=data['country'],
            address=data['address'],
            town=data['town'],
            postcode=data['postcode'],
            phone=data['phone'],
            email=data['email'],
            qr_code_image=qr_image,
            total=data['total']
        )
        billing.save()
        return redirect('billing_list')
    
    return render(request, 'Fruitable/checkout.html', {
        'cart': cart,
        'total_price': total_price,
    })

def billing_list(request):
    billings = BillingDetail.objects.all()
    return render(request, 'Fruitable/BillingList.html', {'billings': billings})

def testimonial_list(request):
    testimonials = Testimonial.objects.all()
    return render(request, 'Fruitable/testimonial.html', {
        'testimonials': testimonials
    })

def image_type_list(request):
    image_types = ImageType.objects.all()
    return render(request, 'Fruitable/image_type_list.html', {'image_types': image_types})



def image_list(request):
    images = Image.objects.all()
    return render(request, 'Fruitable/image_list.html', {'images': images})