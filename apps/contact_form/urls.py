from django.urls import path
from . import views

app_name = 'contact_form'

urlpatterns = [
    path('', views.contact_form_view, name='form'),
    path('success/', views.contact_success, name='success'),
    path('quick-contact/', views.quick_contact_ajax, name='quick_contact'),
]
