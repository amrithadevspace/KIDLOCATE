from django.urls import path
from complaint import views

urlpatterns=[
    path('com/',views.complaint),
    path('view_com1/',views.view_complaint1),
    path('rep/<int:idd>',views.reply),
    path('view_rep/',views.view_reply),
    path('view_com2/',views.view_complaint2),


]