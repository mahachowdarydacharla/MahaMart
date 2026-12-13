from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse
from .models import Product,Cart,Wishlist,Order,OrderItem
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table
from reportlab.lib.styles import getSampleStyleSheet
from xml.sax.saxutils import escape
import io

def home(request):
 q=request.GET.get('q',''); cat=request.GET.get('category','')
 products=Product.objects.all()
 if q: products=products.filter(Q(name__icontains=q)|Q(description__icontains=q))
 if cat: products=products.filter(category=cat)
 return render(request,'shop/home.html',{'products':products,'categories':Product.objects.values_list('category',flat=True).distinct().order_by('category'),'q':q,'category':cat})
def detail(request,pk):
 p=get_object_or_404(Product,pk=pk)
 # Content-based recommendation using shared category and word overlap.
 words=set((p.name+' '+p.description).lower().split())
 candidates=list(Product.objects.exclude(pk=pk))
 candidates.sort(key=lambda x:(x.category==p.category,len(words & set((x.name+' '+x.description).lower().split()))),reverse=True)
 return render(request,'shop/detail.html',{'p':p,'related':candidates[:4]})
def register(request):
 form=UserCreationForm(request.POST or None)
 if request.method=='POST' and form.is_valid():
  login(request,form.save()); return redirect('home')
 return render(request,'shop/form.html',{'form':form,'heading':'Create account'})
@login_required
@require_POST
def add(request,pk):
 p=get_object_or_404(Product,pk=pk)
 row=Cart.objects.filter(user=request.user,product=p).first()
 if (row.quantity if row else 0)>=p.stock: messages.error(request,'Not enough stock.')
 elif row: row.quantity+=1; row.save()
 else: Cart.objects.create(user=request.user,product=p)
 return redirect('cart' if request.POST.get('buy') else 'home')
@login_required
def cart(request):
 rows=Cart.objects.filter(user=request.user).select_related('product')
 return render(request,'shop/cart.html',{'rows':rows,'total':sum(r.total for r in rows)})
@login_required
@require_POST
def change(request,pk):
 row=get_object_or_404(Cart,pk=pk,user=request.user)
 action=request.POST.get('action')
 if action=='remove' or (action=='minus' and row.quantity==1): row.delete()
 elif action=='minus': row.quantity-=1; row.save()
 elif action=='plus' and row.quantity<row.product.stock: row.quantity+=1; row.save()
 return redirect('cart')
@login_required
@require_POST
def wish(request,pk):
 p=get_object_or_404(Product,pk=pk)
 row,created=Wishlist.objects.get_or_create(user=request.user,product=p)
 if not created: row.delete()
 return redirect('wishlist')
@login_required
def wishlist(request): return render(request,'shop/home.html',{'products':Product.objects.filter(wishlist__user=request.user),'heading':'Your wishlist'})
@login_required
def checkout(request):
 if request.method=='POST':
  address=request.POST.get('address','').strip(); phone=request.POST.get('phone','').strip()
  if not address or not phone or len(phone)>20: messages.error(request,'Enter valid delivery details.'); return redirect('checkout')
  with transaction.atomic():
   rows=list(Cart.objects.select_for_update().filter(user=request.user).order_by('product_id'))
   if not rows: return redirect('cart')
   products={p.pk:p for p in Product.objects.select_for_update().filter(pk__in=[r.product_id for r in rows]).order_by('pk')}
   if any(r.quantity>products[r.product_id].stock for r in rows): messages.error(request,'Stock changed. Update your cart.'); return redirect('cart')
   order=Order.objects.create(user=request.user,address=address,phone=phone,total=sum(products[r.product_id].price*r.quantity for r in rows))
   for r in rows:
    p=products[r.product_id]; OrderItem.objects.create(order=order,name=p.name,price=p.price,quantity=r.quantity); p.stock-=r.quantity; p.save()
   Cart.objects.filter(pk__in=[r.pk for r in rows]).delete()
  return redirect('orders')
 return render(request,'shop/checkout.html')
@login_required
def orders(request): return render(request,'shop/orders.html',{'orders':Order.objects.filter(user=request.user).order_by('-created')})
@login_required
def invoice(request,pk):
 o=get_object_or_404(Order,pk=pk,user=request.user); b=io.BytesIO(); s=getSampleStyleSheet()
 data=[['Product','Qty','Amount (INR)']]+[[Paragraph(escape(i.name),s['BodyText']),i.quantity,str(i.price*i.quantity)] for i in o.items.all()]
 SimpleDocTemplate(b).build([Paragraph('MahaMart | Demo order invoice',s['Title']),Paragraph(f'Order: {o} | Customer: {escape(request.user.username)}',s['Normal']),Spacer(1,15),Table(data,colWidths=[260,50,110]),Spacer(1,15),Paragraph(f'Total: INR {o.total} | Demo Cash on Delivery',s['Heading2'])]); return HttpResponse(b.getvalue(),content_type='application/pdf',headers={'Content-Disposition':f'attachment; filename="{o}.pdf"'})
