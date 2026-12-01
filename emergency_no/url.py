from django.urls import path
from emergency_no import views

urlpatterns=[
    path('emer/',views.emergency_no),
    path('view_emer/',views.view_emergency_no),
    path('view_emer2/', views.view_emergency_no2),


]