from django.contrib import admin
from .models import MenuItem

# Register your models here.


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ["name", "price", "description"]
    list_filter = ["price"]
    search_fields = ["name", "description"]
    ordering = ["name"]
