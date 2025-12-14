from django.db import models
from django.utils.translation import gettext_lazy as _

class ServiceInquiry(models.Model):
    service = models.ForeignKey('Service', on_delete=models.CASCADE, related_name='inquiries', verbose_name=_('Xidmət'))
    full_name = models.CharField(_('Tam Ad'), max_length=100)
    email = models.EmailField(_('E-poçt'))
    phone = models.CharField(_('Telefon'), max_length=20)
    age = models.PositiveIntegerField(_('Yaş'), blank=True, null=True)
    preferred_date = models.DateField(_('Tercih Edilən Tarix'), blank=True, null=True)
    preferred_time = models.CharField(_('Tercih Edilən Vaxt'), max_length=50, blank=True)
    message = models.TextField(_('Mesaj/Suallar'), blank=True)
    medical_conditions = models.TextField(_('Tibbi Vəziyyətlər'), blank=True)
    medications = models.TextField(_('Cari Dərmanlar'), blank=True)
    allergies = models.TextField(_('Allergiyalar'), blank=True)
    privacy_consent = models.BooleanField(_('Məxfilik Razılığı'), default=False)
    marketing_consent = models.BooleanField(_('Marketinq Razılığı'), default=False)
    STATUS_CHOICES = [
        ('new', _('Yeni')),
        ('contacted', _('Əlaqə Saxlanılıb')),
        ('scheduled', _('Planlaşdırılıb')),
        ('completed', _('Tamamlanıb')),
        ('cancelled', _('Ləğv Edilib')),
    ]
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='new')
    notes = models.TextField(_('Daxili Qeydlər'), blank=True)
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)

    class Meta:
        verbose_name = _('Xidmət Sorğusu')
        verbose_name_plural = _('Xidmət Sorğuları')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} - {self.service.safe_translation_getter('title', default='Başlıqsız Xidmət')}"