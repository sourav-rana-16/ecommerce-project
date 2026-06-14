from django.contrib import admin
from .models import singup, admins,product,cart,employee,department

admin.site.register(singup)
admin.site.register(admins)
admin.site.register(product)
admin.site.register(cart)
admin.site.register(employee)
admin.site.register(department)
