from django.urls import path
from missing import views

urlpatterns=[
    path('miss/',views.missing),
    path('view_miss/',views.view_missing),
    path('man_miss/',views.manage_missing),
    path('accept/<int:idd>',views.accept),
    path('reject/<int:idd>',views.reject),
    path('view_miss2/',views.view_missing2),
    path('view_miss3/',views.view_missing3),
]
