from django.urls import path
from . import views

urlpatterns=[
  path('',views.home,name="Homepage"),
  path('complaintpage/',views.complaintpage,name="complaintpage"),
  path('statuspage/',views.statuspage,name="statuspages")
]