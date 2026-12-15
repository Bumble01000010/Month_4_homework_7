from django.urls import path
from . import views

urlpatterns = [
    path('', views.ClothListView.as_view(), name='cloth_list'),
]