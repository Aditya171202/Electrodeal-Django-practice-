from django.urls import path
from . import views


urlpatterns = [
    path('',views.products,name="products"),
    path('<int:pk>',views.Productdetailview.as_view(),name="product-detail"),
    path('<slug:slug>',views.Categorydetailview.as_view(),name="cateogry-detail"),
    path("search/",views.search,name="search")
]
