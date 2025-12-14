from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import SiteSettings, SocialLink, WorkingHour

@admin.register(SiteSettings)
class SiteSettingsAdmin(TranslatableAdmin):
    list_display = ['site_title', 'email', 'phone_number', 'updated_at']
    fieldsets = (
        (_('Ümumi Parametrlər'), {
            'fields': (
                'site_title',
                'meta_description',
                'meta_keywords',
                'navbar_brand',
                'footer_brand',
                'footer_description'
            ),
            'description': mark_safe(
                _(
                    'Bu bölmədə saytın ümumi məlumatlarını daxil edin:<br>'
                    '- <strong>Saytın Başlığı</strong>: Saytın əsas başlığı (məsələn, "Dr. Leyla - Tibbi Xidmətlər").<br>'
                    '- <strong>Meta Təsvir</strong>: Saytın axtarış sistemlərində görünəcək qısa təsviri (məsələn, "Peşəkar tibbi xidmətlər və estetik cərrahiyyə").<br>'
                    '- <strong>Meta Açar Sözlər</strong>: Axtarış sistemləri üçün açar sözlər (məsələn, "doktor, tibb, cərrahiyyə").<br>'
                    '- <strong>Naviqasiya Başlığı</strong>: Saytın yuxarı menyusundakı loqo/başlıq (məsələn, "Dr. Leyla").<br>'
                    '- <strong>Alt Başlıq</strong>: Saytın alt hissəsindəki loqo/başlıq (məsələn, "Dr. Leyla Jafarov").<br>'
                    '- <strong>Alt Hissə Təsviri</strong>: Saytın alt hissəsindəki qısa təsvir (məsələn, "Rinoplastika və burun estetikası üzrə peşəkar xidmətlər").'
                )
            )
        }),
        (_('Əlaqə Məlumatları'), {
            'fields': (
                'address',
                'phone_number',
                'email',
                'whatsapp_number',
                'primary_phone',
                'secondary_phone',
                'google_maps_embed'
            ),
            'description': mark_safe(
                _(
                    'Bu bölmədə əlaqə məlumatlarını daxil edin:<br>'
                    '- <strong>Ünvan</strong>: Klinikanın fiziki ünvanı (məsələn, "Bakı, Azərbaycan").<br>'
                    '- <strong>Telefon Nömrəsi</strong>: Əsas əlaqə nömrəsi (məsələn, "+994 50 123 45 67").<br>'
                    '- <strong>E-poçt</strong>: Əlaqə üçün e-poçt ünvanı (məsələn, "info@drleylajafarov.az").<br>'
                    '- <strong>WhatsApp Nömrəsi</strong>: WhatsApp əlaqə nömrəsi (məsələn, "994501234567").<br>'
                    '- <strong>Əsas Telefon</strong>: Əlavə əsas telefon nömrəsi (boş qala bilər).<br>'
                    '- <strong>İkinci Telefon</strong>: Əlavə ikinci telefon nömrəsi (boş qala bilər).<br>'
                    '- <strong>Google Xəritə Kodu</strong>: Google Xəritədən iframe kodunu buraya yapışdırın (xəritənin görünməsi üçün).'
                )
            )
        }),
        (_('Hüquqi Səhifələr'), {
            'fields': (
                'privacy_policy_content',
                'privacy_policy_url',
                'terms_url'
            ),
            'description': mark_safe(
                _(
                    'Bu bölmədə hüquqi səhifələrin məlumatlarını daxil edin:<br>'
                    '- <strong>Məxfilik Siyasəti</strong>: Məxfilik siyasəti mətni (məsələn, "Sizin məxfiliyiniz bizim üçün vacibdir...").<br>'
                    '- <strong>Məxfilik Siyasəti URL</strong>: Məxfilik siyasəti səhifəsinin linki (boş qala bilər).<br>'
                    '- <strong>İstifadə Şərtləri URL</strong>: İstifadə şərtləri səhifəsinin linki (boş qala bilər).'
                )
            )
        }),
        (_('Brendinq'), {
            'fields': ('default_logo',),
            'description': mark_safe(
                _(
                    'Bu bölmədə saytın loqosunu əlavə edin:<br>'
                    '- <strong>Əsas Loqo</strong>: Saytda istifadə olunacaq loqo şəkli (şəkil faylı yükləyin).'
                )
            )
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('site_settings', 'whatsapp', 'facebook_url', 'instagram_url', 'youtube_url', 'linkedin_url', 'order', 'is_active')
    list_filter = ('is_active', 'site_settings')
    search_fields = ('whatsapp', 'facebook_url', 'instagram_url', 'youtube_url', 'linkedin_url')
    ordering = ('order',)
    list_editable = ('order', 'is_active')
    fieldsets = (
        (_('Sosial Media Linkləri'), {
            'fields': (
                'site_settings',
                'whatsapp',
                'facebook_url',
                'instagram_url',
                'youtube_url',
                'linkedin_url',
                'order',
                'is_active'
            ),
            'description': mark_safe(
                _(
                    'Bu bölmədə sosial media linklərini daxil edin:<br>'
                    '- <strong>Sayt Parametrləri</strong>: Bu linklərin bağlı olduğu sayt parametrləri (avtomatik seçilir).<br>'
                    '- <strong>WhatsApp</strong>: WhatsApp nömrəsi (məsələn, "994501234567").<br>'
                    '- <strong>Facebook URL</strong>: Facebook səhifəsinin linki (boş qala bilər).<br>'
                    '- <strong>Instagram URL</strong>: Instagram səhifəsinin linki (boş qala bilər).<br>'
                    '- <strong>YouTube URL</strong>: YouTube kanalının linki (boş qala bilər).<br>'
                    '- <strong>LinkedIn URL</strong>: LinkedIn profilinin linki (boş qala bilər).<br>'
                    '- <strong>Sıralama</strong>: Linklərin görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
                    '- <strong>Aktivdir?</strong>: Linkin saytda görünməsi üçün "Aktiv" seçin.'
                )
            )
        }),
    )

@admin.register(WorkingHour)
class WorkingHourAdmin(admin.ModelAdmin):
    list_display = ['day', 'hours', 'is_closed', 'order']
    list_filter = ['is_closed']
    list_editable = ['hours', 'is_closed', 'order']
    search_fields = ['day', 'hours']
    fieldsets = (
        (_('İş Saatları'), {
            'fields': (
                'site_settings',
                'day',
                'hours',
                'is_closed',
                'order'
            ),
            'description': mark_safe(
                _(
                    'Bu bölmədə iş saatlarını daxil edin:<br>'
                    '- <strong>Sayt Parametrləri</strong>: İş saatlarının bağlı olduğu sayt parametrləri (avtomatik seçilir).<br>'
                    '- <strong>Gün</strong>: Həftənin günü (məsələn, "Bazar ertəsi").<br>'
                    '- <strong>Saatlar</strong>: İş saatları (məsələn, "09:00-17:00").<br>'
                    '- <strong>Bağlıdır?</strong>: Əgər həmin gün bağlıdırsa, bu seçimi aktiv edin.<br>'
                    '- <strong>Sıralama</strong>: Günlərin görünmə sırası (kiçik rəqəm daha yuxarıda görünər).'
                )
            )
        }),
    )