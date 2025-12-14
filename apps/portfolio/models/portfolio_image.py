from django.db import models
from django.utils.translation import gettext_lazy as _

class PortfolioImage(models.Model):
    portfolio_item = models.ForeignKey('PortfolioItem', on_delete=models.CASCADE, 
                                     related_name='images', verbose_name=_('Portfel Elementi'))
    image = models.ImageField(_('Şəkil'), upload_to='portfolio/additional/')
    caption = models.CharField(_('Başlıq'), max_length=200, blank=True)
    image_type = models.CharField(_('Şəkil Tipi'), max_length=20,
                                choices=[
                                    ('before', _('Əvvəl')),
                                    ('after', _('Sonra')),
                                    ('during', _('Prosedur Zamanı')),
                                    ('detail', _('Detal Çəkiliş')),
                                    ('angle', _('Fərqli Bucaq')),
                                ], default='detail')
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktivdir'), default=True)

    class Meta:
        verbose_name = _('Portfel Şəkli')
        verbose_name_plural = _('Portfel Şəkilləri')
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.portfolio_item.safe_translation_getter('title', default='Başlıqsız Element')} - {self.get_image_type_display()}"