from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.hashers import make_password,check_password
from .models import singup, admins,product,cart,order
def delete_product(request,id):
    obj=get_object_or_404(product,id=id)
    obj.delete()
    return redirect('manage_product')


def update_product(request,id):
    obj=get_object_or_404(product,id=id)
    if request.method=='POST':
        obj.name=request.POST.get('name')
        obj.price=request.POST.get('price')
        obj.quantity=request.POST.get('qnty')
        obj.offer=request.POST.get('offer')
        photo=request.FILES.get('photo')
        if photo:
            obj.photo=photo
        obj.save()
        return redirect('manage_product')

    return render(request,'update_product.html',{'product': obj} )


def addproduct(request):
    if request.method=='GET':
        return render(request, 'add_product.html')
    else:
        pname=request.POST.get('name')
        pprice=request.POST.get('price')
        pqnty=request.POST.get('qnty')
        pcategory=request.POST.get('category')
        poffer=request.POST.get('offer')
        pphoto=request.FILES.get('photo')
        pdescription=request.POST.get('description')
        obj=product(name=pname,price=pprice,quantity=pqnty,category=pcategory,offer=poffer,photo=pphoto,description=pdescription)
        obj.save()
        return render(request, 'add_product.html', context={'message':pname+" Product Added successfully!"})

def manage_product(request):
    record=product.objects.all()

    return render(request,'manage_product.html',context={'record':record})

def manage_user(request):
    if request.session.get('admin_email') == None:
        return render(request, 'admin.html', context={'message': 'Login here.................'})
    else:
        record=singup.objects.all()
        return render(request,'manage_user.html',context={'record':record})

def delete_user_admin(request,id):
    if request.session.get('admin_email') == None:
        return render(request, 'admin.html', context={'message': 'Login here.................'})
    else:
        user_obj=get_object_or_404(singup,id=id)
        user_obj.delete()
        return redirect('manage_user')

def update_user(request):
    if request.method == "POST":
        user_id = request.POST.get('id')
        if not user_id:
            return redirect('manage_user')
        user = get_object_or_404(singup, id=user_id)
        user.name = request.POST.get('name')
        user.gender = request.POST.get('gender')
        user.state = request.POST.get('state')
        user.address = request.POST.get('address')

        photo = request.FILES.get('photo')
        if photo:
            user.photo = photo
        user.save()
        return redirect('manage_user')



def admin_login(request):
    if request.method == 'GET':
        return render(request,'admin.html')
    else:
        email=request.POST.get('email')
        password=request.POST.get('password')
        obj = admins.objects.filter(email=email)

        if obj:
            if obj[0].password == password:
                request.session['admin_email'] = email
                return redirect('admin_dashboard')
            else:
                return render(request, 'admin.html', context={'message': 'Invalid Password!'})
        else:
            return render(request, 'admin.html', context={'message': 'Email does not registerd!'})


def admin_dashboard(request):
    if request.session.get('admin_email') is None:
        return render(request, 'admin.html', context={'message': 'Login here'})

    total_products = product.objects.count()
    total_orders = order.objects.count()

    context = {
        'total_products': total_products,
        'total_orders': total_orders,
    }

    return render(request, 'admin_dashboard.html', context)


def admin_logout(request):
    if 'admin_email' in request.session:
        del request.session['admin_email']
        return render(request,'admin.html',context={'message': 'Logout successful!'} )


def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def login(request):
    if request.method == 'GET':
        return render(request,'login.html')
    else:
        email=request.POST.get('email')
        password=request.POST.get('password')
        obj=singup.objects.filter(email=email)
        if obj:
            if check_password(password,obj[0].password):
                request.session['user_email']=email
                return redirect('dashboard')
            else:
                return render(request,'login.html',context={'message':'Invalid Password!'})

        else:
                return render(request,'login.html',context={'message':'email id not registerd !'})


def dashboard(request):
    if request.session.get('user_email')==None:
        return render(request, 'login.html', context={'message': 'Login here'})
    else:
        cart_record=cart.objects.filter(user_email=request.session['user_email'])
        total_cart=len(cart_record)
        request.session['total_cart']=total_cart
        product_list=product.objects.all()
        return render(request,'dashboard.html',{"product":product_list})

def mycart(request):
    if request.session.get('user_email')==None:
        return render(request, 'login.html', context={'message': 'Login here'})
    else:
        cart_record=cart.objects.all()
        return render(request, 'mycart.html',{'cart':cart_record})


def checkout(request):
    if request.session.get('user_email')==None:
        return render(request, 'login.html', context={'message': 'Login here'})
    else:
        pid=request.POST.get('pid')
        get_product_info=product.objects.get(id=pid)
        offer=get_product_info.offer
        price=get_product_info.price
        final_price = int(price) - (int(price) * int(offer) / 100)
        return render(request,'checkout.html',{"product":get_product_info,'final_price':str(final_price)})

def logout(request):
    del request.session['user_email']
    return render(request,'login.html',context={'message':'Logout successful!'})

def settings(request):
    if request.session.get('user_email')==None:
        return render(request, 'login.html', context={'message': 'Login here'})
    else:
        return render(request,'change_password.html')

    

def newuser(request):
    if request.method=='GET':
        return render(request,'newuser.html')
    else:
        name=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        gender=request.POST.get('gender')
        state=request.POST.get('state')
        mobile=request.POST.get('mobile')
        photo=request.FILES['photo']
        address=request.POST.get('address')
        obj=singup(name=name,email=email,password= make_password(password),gender=gender,state=state,mobile=mobile,photo=photo,address=address)
        obj.save()
        return render(request, 'newuser.html', context={'message': name + ' signup successful'})


def add_cart(request,pid):
    if request.session.get('user_email')==None:
        return render(request, 'login.html', context={'message': 'Login here'})
    else:
        record=product.objects.get(id=pid)
        obj=cart(user_email=request.session.get('user_email'),name=record.name,pid=pid,price=record.price,buy_quantity=record.quantity,category=record.category,photo=record.photo,description=record.description,offer=record.offer)
        obj.save()
        return redirect('dashboard')

def delete_cart(request,id):
   record=cart.objects.get(id=id)
   record.delete()
   return redirect('mycart')

def buy(request):
    if request.method == "POST":

        pid = request.POST.get('pid')
        qnty = request.POST.get('qnty')

        prod = get_object_or_404(product, id=pid)

        order.objects.create(
            user_email=request.session['user_email'],
            product_name=prod.name,
            quantity=qnty,
            price=prod.price,
            category=prod.category
        )

        return render(
            request,
            'order_success.html',
            {'product': prod}
        )

    return render(request, 'checkout.html')
def inbox(request):
    return render(request,'inbox.html')

def orders(request):

    if request.session.get('user_email') is None:
        return redirect('login')

    orders_data = order.objects.filter(
        user_email=request.session['user_email']
    )

    return render(
        request,
        'orders.html',
        {'orders': orders_data}
    )

def search(request):
    query=request.GET.get('q')
    products=product.objects.filter(name__icontains=query)
    return render(request,'search.html',{'products':products,'query':query})


