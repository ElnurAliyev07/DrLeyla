from django.db import models
from parler.models import TranslatableModel, TranslatedFields
from django.utils.translation import gettext_lazy as _
from django.core.cache import cache

class SiteSettings(TranslatableModel):
    translations = TranslatedFields(
        site_title=models.CharField(_('Saytın Başlığı'), max_length=100, default="Dr. Leyla - Tibbi Peşəkar"),
        meta_description=models.TextField(_('Meta Təsvir'), default="Dr. Leyla - Peşəkar Tibbi Xidmətlər"),
        meta_keywords=models.CharField(_('Meta Açar Sözlər'), max_length=200, default="doktor, tibb, səhiyyə, cərrahiyyə, estetik"),
        navbar_brand=models.CharField(_('Naviqasiya Başlığı'), max_length=50, default="Dr. Leyla"),
        footer_brand=models.CharField(_('Alt Başlıq'), max_length=100, default="Dr. Leyla Jafarov"),
        footer_description=models.TextField(_('Alt Hissə Təsviri'),
            default="Rinoplastika və burun estetikası sahəsində peşəkar xidmətlər. İllər boyu təcrübə və xəstə məmnuniyyəti bizim prioritetimizdir."),
        privacy_policy_content=models.TextField(_('Məxfilik Siyasəti Mətni'),
            default="Sizin məxfiliyiniz bizim üçün vacibdir. Bu Məxfilik Siyasəti sizin şəxsi məlumatlarınızı necə topladığımızı, istifadə etdiyimizi və qoruduğumuzu izah edir. Biz adınız, telefon nömrəniz və e-poçt ünvanınız kimi məlumatları sorğularınızı işləmək və xidmətlərimizi təmin etmək üçün toplayırıq. Məlumatlarınız təhlükəsiz saxlanılır və qanunla tələb olunmadıqca üçüncü tərəflərlə paylaşılmır.")
    )
    address = models.CharField(_('Ünvan'), max_length=200, default="Bakı, Azərbaycan")
    phone_number = models.CharField(_('Telefon Nömrəsi'), max_length=20, default="+994 50 123 45 67")
    email = models.EmailField(_('E-poçt'), default="info@drleylajafarov.az")
    whatsapp_number = models.CharField(_('WhatsApp Nömrəsi'), max_length=20, default="994501234567")
    primary_phone = models.CharField(_('Əsas Telefon'), max_length=20, blank=True)
    secondary_phone = models.CharField(_('İkinci Telefon'), max_length=20, blank=True)
    google_maps_embed = models.TextField(
        _('Google Xəritə Kodu'),
        blank=True,
        null=True,
        help_text=_("Google Xəritədən iframe kodunu buraya yapışdırın")
    )
    privacy_policy_url = models.URLField(_('Məxfilik Siyasəti URL'), blank=True)
    terms_url = models.URLField(_('İstifadə Şərtləri URL'), blank=True)
    default_logo = models.ImageField(
        upload_to="site/logos/",
        blank=True,
        null=True,
        verbose_name=_("Əsas Loqo")
    )
    
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)

    class Meta:
        verbose_name = _('Sayt Parametrləri')
        verbose_name_plural = _('Sayt Parametrləri və Kontakt məlumatları')

    def __str__(self):
        return self.site_title or "Sayt Parametrləri"

    def save(self, *args, **kwargs):
        if not self.pk and SiteSettings.objects.exists():
            raise ValueError("Yalnız bir Sayt Parametrləri nümunəsi ola bilər")
        super().save(*args, **kwargs)
        cache.delete('site_settings')

class SocialLink(models.Model):
    whatsapp = models.CharField(_('WhatsApp'), max_length=20, blank=True)
    facebook_url = models.URLField(_('Facebook URL'), blank=True)
    instagram_url = models.URLField(_('Instagram URL'), blank=True)
    youtube_url = models.URLField(_('YouTube URL'), blank=True)
    linkedin_url = models.URLField(_('LinkedIn URL'), blank=True)
    site_settings = models.ForeignKey(SiteSettings, on_delete=models.CASCADE, related_name='social_links')
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktivdir?'), default=True)

    class Meta:
        verbose_name = _('Sosial Media Linki')
        verbose_name_plural = _('Sosial Media Linkləri')
        ordering = ['order']

    def __str__(self):
        return f"Sayt Parametrləri üçün Sosial Linklər {self.site_settings}"

class WorkingHour(models.Model):
    site_settings = models.ForeignKey(SiteSettings, on_delete=models.CASCADE, related_name='working_hours')
    day = models.CharField(_('Gün'), max_length=50)
    hours = models.CharField(_('Saatlar'), max_length=50, blank=True)
    is_closed = models.BooleanField(_('Bağlıdır?'), default=False)
    order = models.PositiveIntegerField(_('Sıralama'), default=0)

    class Meta:
        verbose_name = _('İş Saatı')
        verbose_name_plural = _('İş Saatları')
        ordering = ['order']

    def __str__(self):
        return f"{self.day}: {self.hours or 'Bağlı'}"