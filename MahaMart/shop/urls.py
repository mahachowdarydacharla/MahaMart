from django.urls import path
from django.contrib.auth import views as auth
from . import views as v
urlpatterns=[path('',v.home,name='home'),path('product/<int:pk>/',v.detail,name='detail'),path('register/',v.register,name='register'),path('login/',auth.LoginView.as_view(template_name='shop/form.html',extra_context={'heading':'Login'}),name='login'),path('logout/',auth.LogoutView.as_view(),name='logout'),path('cart/',v.cart,name='cart'),path('add/<int:pk>/',v.add,name='add'),path('change/<int:pk>/',v.change,name='change'),path('wish/<int:pk>/',v.wish,name='wish'),path('wishlist/',v.wishlist,name='wishlist'),path('checkout/',v.checkout,name='checkout'),path('orders/',v.orders,name='orders'),path('invoice/<int:pk>/',v.invoice,name='invoice')]

from django.http import HttpResponse

def sitemap_view(request):
    xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>https://mahamart.onrender.com/</loc>
    </url>
</urlset>"""
    return HttpResponse(xml, content_type="application/xml")

urlpatterns.append(path("sitemap.xml", sitemap_view))
