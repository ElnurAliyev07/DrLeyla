from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from parler.models import TranslatableModel, TranslatedFields

class BlogCategory(TranslatableModel):
    translations = TranslatedFields(
        name=models.CharField(_('Ad'), max_length=100),
        description=models.TextField(_('Təsvir'), blank=True),
    )
    slug = models.SlugField(unique=True, blank=True, null=True)
    color = models.CharField(_('Rəng'), max_length=7, default='#007bff', help_text=_('Heksadecimal rəng kodu'))
    icon = models.CharField(_('İkon Sinfi'), max_length=50, default='fas fa-folder')
    is_active = models.BooleanField(_('Aktiv'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Bloq Kateqoriyası')
        verbose_name_plural = _('Bloq Kateqoriyaları')
        ordering = ['translations__name']

    def __str__(self):
        return self.safe_translation_getter('name', default='Adsız Kateqoriya')

    def get_absolute_url(self):
        return reverse('blog:category', kwargs={'slug': self.slug})

    def get_post_count(self):
        return self.posts.filter(is_published=True).count()