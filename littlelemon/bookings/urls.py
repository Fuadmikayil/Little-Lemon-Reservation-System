from django.urls import path
from . import views

urlpatterns = [
    path('', views.booking_view, name='booking'),
    path('api/bookings/', views.booking_json, name='booking_json'),
    
]

