from django.urls import path
from django.contrib.auth import views as auth
from . import views as v
urlpatterns=[path('',v.home,name='home'),path('product/<int:pk>/',v.detail,name='detail'),path('register/',v.register,name='register'),path('login/',auth.LoginView.as_view(template_name='shop/form.html',extra_context={'heading':'Login'}),name='login'),path('logout/',auth.LogoutView.as_view(),name='logout'),path('cart/',v.cart,name='cart'),path('add/<int:pk>/',v.add,name='add'),path('change/<int:pk>/',v.change,name='change'),path('wish/<int:pk>/',v.wish,name='wish'),path('wishlist/',v.wishlist,name='wishlist'),path('checkout/',v.checkout,name='checkout'),path('orders/',v.orders,name='orders'),path('invoice/<int:pk>/',v.invoice,name='invoice')]
