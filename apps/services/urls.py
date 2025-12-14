from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    path('', views.service_list, name='list'),
    path('inquiry/', views.service_inquiry, name='inquiry'),
    path('api/', views.services_api, name='api'),
    path('<slug:slug>/', views.service_detail, name='detail'),
]
