from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "barcode",
            "name",
            "category",
            "purchase_price",
            "selling_price",
            "stock",
        ]

    def clean_purchase_price(self):
        price = self.cleaned_data["purchase_price"]
        if price < 0:
            raise forms.ValidationError("Harga beli tidak boleh negatif")
        return price

    def clean_selling_price(self):
        price = self.cleaned_data["selling_price"]
        if price < 0:
            raise forms.ValidationError("Harga jual tidak boleh negatif")
        return price

    def clean_stock(self):
        stock = self.cleaned_data["stock"]
        if stock < 0:
            raise forms.ValidationError("Stok tidak boleh negatif")
        return stock
