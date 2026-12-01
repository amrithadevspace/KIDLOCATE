from django.urls import path
from police import views


urlpatterns=[
    path('pol/',views.police),
    path('man_pol/',views.manage_police),
    path('accept/<int:idd>',views.accept),
    path('reject/<int:idd>',views.reject),
]