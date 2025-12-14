from django.db import models
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields

class ServiceFAQ(TranslatableModel):
    service = models.ForeignKey('Service', on_delete=models.CASCADE, related_name='faqs', verbose_name=_('Xidmət'))
    translations = TranslatedFields(
        question=models.CharField(_('Sual'), max_length=300),
        answer=models.TextField(_('Cavab')),
    )
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktivdir'), default=True)

    class Meta:
        verbose_name = _('Xidmət FAQ')
        verbose_name_plural = _('Xidmət FAQ-ları')
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.service.safe_translation_getter('title', default='Başlıqsız Xidmət')} - {self.safe_translation_getter('question', default='Adsız Sual')}"