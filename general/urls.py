from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path('newuser/', views.newuser, name='newuser'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout, name='logout'),
    path('settings/', views.settings, name='settings'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('admin_logout/', views.admin_logout, name='admin_logout'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('manage_user/', views.manage_user, name='manage_user'),
    path('update_user/', views.update_user, name='update_user'),
    path('delete_user_admin/<int:id>/',views.delete_user_admin,name='delete_user_admin'),
    path('addproduct',views.addproduct,name='addproduct'),
    path('checkout',views.checkout,name='checkout'),
    path('manage_product/',views.manage_product,name='manage_product'),
    path('update-product/<int:id>/', views.update_product,name='update_product'),
    path('delete-product/<int:id>/',views.delete_product,name='delete_product'),
    path('buy', views.buy, name='buy'),
    path('add_cart/<int:pid>/', views.add_cart, name='add_cart'),
    path('mycart',views.mycart,name='mycart'),
    path('delete-cart/<int:id>/',views.delete_cart,name='delete_cart'),
    path('inbox/',views.inbox,name='inbox'),
    path('orders/',views.orders,name='orders'),
    path('admin_dashboard/',views.admin_dashboard,name='admin_home'),
    path('search/',views.search,name='search')
]