from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("create/", views.product_create, name="product_create"),
    path("update/<int:pk>/", views.product_update, name="product_update"),
    path("delete/<int:pk>/", views.product_delete, name="product_delete"),
    path("cashier/", views.cashier, name="cashier"),
    path("remove/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("save/", views.save_transaction, name="save_transaction"),
]