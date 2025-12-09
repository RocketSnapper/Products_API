from django.urls import path
from . import views

urlpatterns = [     
    path('', views.products),
    path('<int:pk>/', views.specific_product)
   
]