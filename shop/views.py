from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.core.paginator import Paginator, EmptyPage,InvalidPage

from shop.models import Category, Product

# Create your views here.
def demo(request):
   return render(request, 'home.html')
   #return render(request, 'index.html')
#def calculations(request):
   # return render(request, 'result.html') # o/p in urls
   #val1 = int(request.POST['val1'])
   #val2 = int(request.POST['val2'])

   #res1 = val1 + val2
   #res2 = val1 - val2
   #res3 = val1 * val2
   #res4 = val1 / val2 

   #return render(request, 'result.html' , {'add':res1, 'sub':res2, 'mul':res3,'div':res4 } )

def add(request):
   val1 = int(request.POST['num1'])
   val2 = int(request.POST['num2'])
   res=val1 + val2
   return render (request, 'home.html', {'result':res})
def allProdCat(request,c_slug=None):
   c_page = None
   products_list = None

   if c_slug != None:
      c_page = get_object_or_404(Category, slug=c_slug)
      products_list = Product.objects.filter(category=c_page, available=True)
   else:
      products_list = Product.objects.all().filter(available=True)

   paginator = Paginator(products_list,6)
   try:
      page = int(request.GET.get('page', '1'))
   except:
      page=1
   try:
      Products = paginator.page(page)
   except (EmptyPage, InvalidPage):
      Products = paginator.page(paginator.num_pages)
   return render(request, 'category.html',{'category':c_page,'products':Products})

def proDetail(request, c_slug, product_slug):
   try:
      product =Product.objects.get(category__slug=c_slug, slug=product_slug)
   except Exception as e:
      raise e
   return render(request, 'product.html', {'product':product})