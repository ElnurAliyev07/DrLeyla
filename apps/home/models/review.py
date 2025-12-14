from django.db import models
from parler.models import TranslatableModel, TranslatedFields
from django.utils.translation import gettext_lazy as _

class Review(TranslatableModel):
    translations = TranslatedFields(
        patient_name=models.CharField(_('Xəstə Adı'), max_length=100),
        review_text=models.TextField(_('Rəy Mətni')),
        patient_location=models.CharField(_('Xəstə Məkanı'), max_length=100, blank=True),
        section_title=models.CharField(_('Bölmə Başlığı'), max_length=200, default='Xəstə Rəyləri', blank=True),
        section_description=models.TextField(_('Bölmə Təsviri'), default='Xəstələrimizin təcrübələri haqqında rəyləri', blank=True),
    )
    rating = models.PositiveIntegerField(_('Reytinq'), choices=[(i, i) for i in range(1, 6)], default=5)
    photo = models.ImageField(_('Xəstə Şəkli'), upload_to='reviews/', blank=True, null=True)
    is_featured = models.BooleanField(_('Seçilmişdir?'), default=False)
    is_active = models.BooleanField(_('Aktivdir?'), default=True)
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)

    class Meta:
        verbose_name = _('Rəy')
        verbose_name_plural = _('Pasient Rəyləri')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.safe_translation_getter('patient_name', any_language=True)} - {self.rating} ulduz"