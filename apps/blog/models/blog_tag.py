from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from parler.models import TranslatableModel, TranslatedFields

class BlogTag(TranslatableModel):
    translations = TranslatedFields(
        name=models.CharField(_('Ad'), max_length=50),
    )
    slug = models.SlugField(unique=True, blank=True, null=True)
    is_active = models.BooleanField(_('Aktiv'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Bloq Etiketi')
        verbose_name_plural = _('Bloq Etiketləri')
        ordering = ['translations__name']

    def __str__(self):
        return self.safe_translation_getter('name', default='Adsız Etiket')

    def get_absolute_url(self):
        return reverse('blog:tag', kwargs={'slug': self.slug})