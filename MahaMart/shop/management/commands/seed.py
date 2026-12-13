from django.core.management.base import BaseCommand
from shop.models import Product
class Command(BaseCommand):
 def handle(self,*args,**kwargs):
  for name,cat,price,emoji in [('Wireless Headphones','Electronics',999,'🎧'),('Smart Watch','Electronics',1499,'⌚'),('Floral Kurti','Fashion',599,'👗'),('Casual Shirt','Fashion',699,'👕'),('Classic Sneakers','Footwear',799,'👟'),('Handbag','Accessories',699,'👜'),('Skincare Kit','Beauty',499,'🧴'),('Coffee Mug','Home',299,'☕'),('Notebook Set','Stationery',199,'📚')]:
   Product.objects.get_or_create(name=name,defaults={'category':cat,'price':price,'emoji':emoji,'description':f'{name} — sample product for the MahaMart demonstration.','stock':20})
  self.stdout.write('Sample products ready.')
