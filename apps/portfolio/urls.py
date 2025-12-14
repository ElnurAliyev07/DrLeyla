from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.portfolio_list, name='list'),
    path('api/', views.portfolio_api, name='api'),
    path('<slug:slug>/', views.portfolio_detail, name='detail'),
]
