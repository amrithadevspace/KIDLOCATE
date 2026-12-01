from django.urls import path
from temp import views

urlpatterns=[

    path("main/",views.main),
    path("admin/",views.admin),
    path("police/",views.police),
    path("user/",views.user),
]