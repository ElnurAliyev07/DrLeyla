from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator, MaxValueValidator
from parler.models import TranslatableModel, TranslatedFields

class PortfolioReview(TranslatableModel):
    portfolio_item = models.ForeignKey('PortfolioItem', on_delete=models.CASCADE, 
                                     related_name='reviews', verbose_name=_('Portfel Elementi'))
    translations = TranslatedFields(
        review_text=models.TextField(_('Rəy Mətni')),
        patient_name=models.CharField(_('Pasyentin Adı'), max_length=100,
                                    help_text=_('Məxfilik üçün baş hərflər və ya təxəllüs istifadə edin')),
    )
    
    rating = models.PositiveIntegerField(_('Reytinq'), 
                                       validators=[MinValueValidator(1), MaxValueValidator(5)],
                                       default=5)
    review_date = models.DateField(_('Rəy Tarixi'), auto_now_add=True)
    is_verified = models.BooleanField(_('Təsdiqlənib'), default=False,
                                    help_text=_('Rəyin orijinallığı təsdiqlənib'))
    is_active = models.BooleanField(_('Aktivdir'), default=True)

    class Meta:
        verbose_name = _('Portfel Rəyi')
        verbose_name_plural = _('Portfel Rəyləri')
        ordering = ['-review_date']

    def __str__(self):
        return f"{self.patient_name} - {self.portfolio_item.safe_translation_getter('title', default='Başlıqsız Element')}"