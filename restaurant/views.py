from django.shortcuts import render, get_object_or_404
from .models import MenuItem

# Create your views here.

def home(request):
    """Homepage view"""
    return render(request, 'restaurant/home.html')

def about(request):
    """About page view"""
    return render(request, 'restaurant/about.html')

def menu(request):
    """Menu page view showing all menu items in alphabetical order"""
    menu_items = MenuItem.objects.all().order_by('name')
    return render(request, 'restaurant/menu.html', {'menu_items': menu_items})

def menu_item_detail(request, item_id):
    """Individual menu item detail view"""
    menu_item = get_object_or_404(MenuItem, id=item_id)
    return render(request, 'restaurant/menu_item_detail.html', {'menu_item': menu_item})

def book(request):
    """Book a table page view"""
    return render(request, 'restaurant/book.html')
