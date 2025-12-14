# contact_form/apps.py
from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

class ContactFormConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.contact_form"
    verbose_name = _("8. Əlaqə Formu")  # Admin paneldə görsənən ad
