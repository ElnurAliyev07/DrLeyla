from django.db import models
from parler.models import TranslatableModel, TranslatedFields
from django.utils.translation import gettext_lazy as _

class Section(TranslatableModel):
    class PageType(models.TextChoices):
        SERVICE = "service", _("Xidmətlərimiz")
        RESULTS = "results", _("Nəticələrimiz")
        ABOUT = "about", _("Dr. Leyla ilə Tanışlıq")
        REVIEWS = "reviews", _("Xəstə Rəyləri")
        BLOG = "blog", _("Son Məqalələr")
        APPOINTMENT = "appointment", _("Görüş Planlaşdırma")

    page_type = models.CharField(
        max_length=20,
        choices=PageType.choices,
        default=PageType.SERVICE
    )

    translations = TranslatedFields(
        title=models.CharField(_('Başlıq'), max_length=200),
        description=models.TextField(_('Açıqlama'), blank=True),
    )
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktivdir?'), default=True)

    class Meta:
        verbose_name = _('Bölmə')
        verbose_name_plural = _('Section Başlıqları')
        ordering = ["order"]

    def __str__(self):
        return f"[{self.page_type}] {self.safe_translation_getter('title', any_language=True)}"
    