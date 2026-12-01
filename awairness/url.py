from django.urls import path
from awairness import views

urlpatterns=[
       path("awair/",views.awairness),
       path("view_awair/",views.view_awairness),


]