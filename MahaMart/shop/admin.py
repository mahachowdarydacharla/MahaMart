from django.contrib import admin
from .models import Product,Order,OrderItem
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
 list_display=('name','category','price','stock')
 search_fields=('name','category')
class Items(admin.TabularInline):
 model=OrderItem
 extra=0
 readonly_fields=('name','price','quantity')
 can_delete=False
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
 list_display=('id','user','total','status','created')
 list_filter=('status',)
 readonly_fields=('user','total','address','phone','created')
 inlines=[Items]
