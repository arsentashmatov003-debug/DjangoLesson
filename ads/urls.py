from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_ads, name='all_ads'),
    path('active/', views.active_ads, name='active_ads'),
]
