from django.urls import path

from .views import (
    ProductSearchView,
    ProductDetailView,
    CategoryProductsView
)

urlpatterns = [

    path(
        "search/",
        ProductSearchView.as_view(),
        name="product-search"
    ),

    path(
        "<int:id>/",
        ProductDetailView.as_view(),
        name="product-detail"
    ),

    path(
        "category/<str:category>/",
        CategoryProductsView.as_view(),
        name="category-products"
    ),

]