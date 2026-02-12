from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm
from decimal import Decimal
from django.contrib import messages
from django.utils import timezone
from .models import Sale, SaleItem

def product_list(request):
    products = Product.objects.all()
    return render(request, "inventory/product_list.html", {"products": products})


def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()

    return render(request, "inventory/product_form.html", {"form": form})


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)

    return render(request, "inventory/product_form.html", {"form": form})


def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if request.method == "POST":
        product.delete()
        return redirect("product_list")

    return render(
        request,
        "inventory/product_confirm_delete.html",
        {"product": product},
    )

def cashier(request):
    products = Product.objects.all()
    cart = request.session.get("cart", {})

    if request.method == "POST":
        barcode = request.POST.get("barcode")

        # VALIDASI BARCODE KOSONG
        if not barcode:
            messages.error(request, "Barcode kosong.")
            return redirect("cashier")

        try:
            product = Product.objects.get(barcode=barcode)
        except Product.DoesNotExist:
            messages.error(request, "Produk tidak ditemukan.")
            return redirect("cashier")

        # VALIDASI STOK
        if product.stock <= 0:
            messages.error(request, "Stok habis.")
            return redirect("cashier")

        product_id = str(product.id)

        if product_id in cart:
            cart[product_id]["qty"] += 1
        else:
            cart[product_id] = {
                "name": product.name,
                "price": float(product.selling_price),
                "qty": 1,
                "subtotal": 0,
            }

        # hitung ulang subtotal
        for item in cart.values():
            item["subtotal"] = item["qty"] * item["price"]

        request.session["cart"] = cart
        messages.success(request, f"{product.name} ditambahkan.")
        return redirect("cashier")

    total = 0
    for item in cart.values():
        item["subtotal"] = item["qty"] * item["price"]
        total += item["subtotal"]

    return render(
        request,
        "inventory/cashier.html",
        {
            "products": products,
            "cart": cart,
            "total": total,
        },
    )

def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    if product_id in cart:
        del cart[product_id]
        request.session["cart"] = cart
    return redirect("cashier")


def save_transaction(request):
    cart = request.session.get("cart", {})

    if not cart:
        return redirect("cashier")

    total = sum(
        Decimal(item["price"]) * item["qty"]
        for item in cart.values()
    )

    sale = Sale.objects.create(total=total)

    for product_id, item in cart.items():
        SaleItem.objects.create(
            sale=sale,
            product_id=product_id,
            quantity=item["qty"],
            price=item["price"],
        )

        # potong stok
        product = Product.objects.get(id=product_id)
        product.stock -= item["qty"]
        product.save()

    request.session["cart"] = {}

    return redirect("cashier")
