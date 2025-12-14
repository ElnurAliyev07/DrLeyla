from django.db import models
from django.utils.translation import gettext_lazy as _

class ServiceImage(models.Model):
    service = models.ForeignKey('Service', on_delete=models.CASCADE, related_name='images', verbose_name=_('Xidmət'))
    image = models.ImageField(_('Şəkil'), upload_to='services/gallery/')
    caption = models.CharField(_('Başlıq'), max_length=200, blank=True)
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktivdir'), default=True)

    class Meta:
        verbose_name = _('Xidmət Şəkli')
        verbose_name_plural = _('Xidmət Şəkilləri')
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.service.safe_translation_getter('title', default='Başlıqsız Xidmət')} - Şəkil {self.id}"