from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator

class ContactSubmission(models.Model):
    INQUIRY_TYPES = [
        ('appointment', _('Görüş Sorğusu')),
        ('consultation', _('Məsləhətləşmə')),
        ('information', _('Ümumi Məlumat')),
        ('emergency', _('Təcili')),
        ('other', _('Digər')),
    ]

    # Contact Information
    full_name = models.CharField(_('Tam Ad'), max_length=100)
    email = models.EmailField(_('E-poçt'))
    phone_regex = RegexValidator(regex=r'^\+?1?\d{9,15}$', message=_("Telefon nömrəsi '+999999999' formatında olmalıdır. Maksimum 15 rəqəmə icazə verilir."))
    phone = models.CharField(_('Telefon'), validators=[phone_regex], max_length=17)

    # Inquiry Details
    inquiry_type = models.CharField(_('Sorğu Tipi'), max_length=20, choices=INQUIRY_TYPES, default='appointment')
    subject = models.CharField(_('Mövzu'), max_length=200)
    message = models.TextField(_('Mesaj'))

    # Optional Fields
    preferred_date = models.DateField(_('Tercih Edilən Tarix'), blank=True, null=True)
    preferred_time = models.CharField(_('Tercih Edilən Vaxt'), max_length=50, blank=True)

    # Privacy
    privacy_consent = models.BooleanField(_('Məxfilik Razılığı'), default=False)
    marketing_consent = models.BooleanField(_('Marketinq Razılığı'), default=False)

    # System Fields
    ip_address = models.GenericIPAddressField(_('IP Ünvanı'), blank=True, null=True)
    user_agent = models.TextField(_('User Agent'), blank=True)

    # Status
    STATUS_CHOICES = [
        ('new', _('Yeni')),
        ('read', _('Oxunub')),
        ('replied', _('Cavablandırılıb')),
        ('closed', _('Bağlanıb')),
    ]
    status = models.CharField(_('Status'), max_length=10, choices=STATUS_CHOICES, default='new')
    admin_notes = models.TextField(_('Admin Qeydləri'), blank=True)

    # Timestamps
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)

    class Meta:
        verbose_name = _('Əlaqə Sorğusu')
        verbose_name_plural = _('Əlaqə Sorğuları')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} - {self.subject}"