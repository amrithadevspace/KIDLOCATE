from django.urls import  path
from feedback import views

urlpatterns=[
    path("feed/",views.feedback),
    path("view_feed/",views.view_feedback),
    path("view_feed2/",views.view_feedback2),

]