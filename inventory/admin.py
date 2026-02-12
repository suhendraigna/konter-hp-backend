from django.contrib import admin
from .models import Product
from .models import Sale, SaleItem

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "barcode",
        "name",
        "category",
        "purchase_price",
        "selling_price",
        "stock",
        "created_at",
    )

    search_fields = ("name", "barcode")
    list_filter = ("category",)

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ("id", "date", "total")


@admin.register(SaleItem)
class SaleItemAdmin(admin.ModelAdmin):
    list_display = ("sale", "product", "quantity", "price")
