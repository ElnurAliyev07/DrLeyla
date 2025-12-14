from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from parler.models import TranslatableModel, TranslatedFields

class PortfolioCategory(TranslatableModel):
    translations = TranslatedFields(
        name=models.CharField(_('Kateqoriya Adı'), max_length=100),
        description=models.TextField(_('Təsvir'), blank=True),
    )
    slug = models.SlugField(_('Slug'), max_length=100, unique=True, blank=True)
    icon_class = models.CharField(_('İkon Sinfi'), max_length=50, default='bi-images',
                                 help_text=_('Bootstrap ikon sinfi'))
    color = models.CharField(_('Rəng'), max_length=7, default='#2563eb',
                            help_text=_('Heksadecimal rəng kodu'))
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktivdir'), default=True)
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)

    class Meta:
        verbose_name = _('Portfel Kateqoriyası')
        verbose_name_plural = _('Portfel Kateqoriyaları')
        ordering = ['order', 'id']

    def __str__(self):
        return self.safe_translation_getter('name', default='Adsız Kateqoriya')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.safe_translation_getter('name', default='unnamed'))
            base_slug = self.slug
            counter = 1
            while PortfolioCategory.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('portfolio:category', kwargs={'slug': self.slug})