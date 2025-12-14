from django.db import models
from django.utils.translation import gettext_lazy as _

class BlogNewsletter(models.Model):
    email = models.EmailField(_('E-poçt'), unique=True)
    name = models.CharField(_('Ad'), max_length=100, blank=True)
    is_active = models.BooleanField(_('Aktiv'), default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    unsubscribed_at = models.DateTimeField(_('Abunəlikdən Çıxma Tarixi'), blank=True, null=True)

    class Meta:
        verbose_name = _('Xəbər Bülleteni Abunəliyi')
        verbose_name_plural = _('Xəbər Bülleteni Abunəlikləri')
        ordering = ['-subscribed_at']

    def __str__(self):
        return self.email