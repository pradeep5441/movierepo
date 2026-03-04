from django.shortcuts import render
from .forms import Cartform

# Create your views here.
def add_views(request):        
    form=Cartform()
    return render(request,'testapp/add.html',{'form':form})

def home_view(request):
    if request.method == 'POST':
        items=request.POST['items']
        quantity=request.POST['quantity']
        response = render(request,'testapp/home.html')
        response.set_cookie(items,quantity)
        return response
    else:
        return render(request,'testapp/home.html')

def display_view(request):
    var=request.COOKIES.items
    print(var)
    return render(request,'testapp/display.html',{'var':var})
