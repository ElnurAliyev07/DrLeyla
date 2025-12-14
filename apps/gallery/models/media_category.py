from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from parler.models import TranslatableModel, TranslatedFields

class MediaCategory(TranslatableModel):
    translations = TranslatedFields(
        name=models.CharField(_('Ad'), max_length=100),
        description=models.TextField(_('Təsvir'), blank=True),
    )
    slug = models.SlugField(unique=True)
    icon = models.CharField(_('İkon Sinfi'), max_length=50, default='fas fa-folder')
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktiv'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Media Kateqoriyası')
        verbose_name_plural = _('Media Kateqoriyaları')
        ordering = ['order', 'translations__name']

    def __str__(self):
        return self.safe_translation_getter('name', default='Adsız Kateqoriya')

    def get_absolute_url(self):
        return reverse('gallery:category', kwargs={'slug': self.slug})

    def get_album_count(self):
        return self.albums.filter(is_active=True).count()