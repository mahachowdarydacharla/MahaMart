from django.db import models
from django.contrib.auth.models import User
class Product(models.Model):
 name=models.CharField(max_length=150)
 category=models.CharField(max_length=80)
 description=models.TextField()
 price=models.DecimalField(max_digits=10,decimal_places=2)
 stock=models.PositiveIntegerField(default=10)
 image=models.URLField(blank=True)
 emoji=models.CharField(max_length=20,default='🛍️')
 def __str__(self): return self.name
class Cart(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE)
 product=models.ForeignKey(Product,on_delete=models.CASCADE)
 quantity=models.PositiveIntegerField(default=1)
 class Meta: unique_together=('user','product')
 @property
 def total(self): return self.quantity*self.product.price
class Wishlist(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE)
 product=models.ForeignKey(Product,on_delete=models.CASCADE)
 class Meta: unique_together=('user','product')
class Order(models.Model):
 user=models.ForeignKey(User,on_delete=models.CASCADE)
 address=models.TextField()
 phone=models.CharField(max_length=20)
 total=models.DecimalField(max_digits=12,decimal_places=2)
 created=models.DateTimeField(auto_now_add=True)
 status=models.CharField(max_length=30,choices=[(x,x) for x in ['Confirmed','Packed','Shipped','Out for delivery','Delivered']],default='Confirmed')
 def __str__(self): return f'MM{self.pk:05d}'
class OrderItem(models.Model):
 order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
 name=models.CharField(max_length=150)
 price=models.DecimalField(max_digits=10,decimal_places=2)
 quantity=models.PositiveIntegerField()
