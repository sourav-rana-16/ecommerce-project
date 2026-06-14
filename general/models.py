from django.db import models

class singup(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    mobile=models.CharField(max_length=100)
    photo = models.ImageField(upload_to='user_photos/',null=True,blank=True)
    address=models.TextField(max_length=100)


class admins(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)


class product(models.Model):
    name=models.CharField(max_length=100)
    price=models.IntegerField()
    quantity=models.IntegerField()
    category=models.CharField(max_length=100)
    photo=models.ImageField(upload_to='product_photos/',null=True,blank=True)
    description=models.TextField()
    offer=models.TextField()

class cart(models.Model):
    pid=models.CharField(max_length=100,default='na')
    user_email=models.CharField(max_length=255)
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    buy_quantity = models.IntegerField()
    category = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='cart_photos/',null=True,blank=True)
    description = models.TextField()
    offer = models.TextField()

class department(models.Model):
    name=models.CharField(max_length=100)

class employee(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    department=models.ForeignKey(department,on_delete=models.CASCADE)

class order(models.Model):
    user_email = models.CharField(max_length=255)
    product_name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.IntegerField()
    category = models.CharField(max_length=100, default='General')

    def __str__(self):
        return self.product_name

class Inbox(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()





