from django.urls import path
from user import views

urlpatterns=[
    path('user/',views.user),
    path('view_user/',views.view_user),
    path("view_user2/",views.view_user2),

]