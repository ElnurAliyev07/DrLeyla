from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from django.utils.html import format_html
from parler.admin import TranslatableAdmin
from ..models import MediaItem

@admin.register(MediaItem)
class MediaItemAdmin(TranslatableAdmin):
    list_display = ['get_title', 'album', 'media_type', 'date_taken', 'is_active', 'preview']
    list_filter = ['media_type', 'album__category', 'album', 'is_active', 'date_taken']
    search_fields = ['translations__title', 'translations__description', 'album__translations__title']
    list_editable = ['is_active']
    date_hierarchy = 'date_taken'

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('album', 'media_type', 'title'),
            'description': mark_safe(
                'Bu bölmədə media elementinin əsas məlumatlarını daxil edin:<br>'
                '- <strong>Albom</strong>: Elementin aid olduğu albomu seçin.<br>'
                '- <strong>Media Tipi</strong>: Elementin tipini seçin (Şəkil və ya Video).<br>'
                '- <strong>Başlıq</strong>: Elementin başlığı (boş qala bilər).'
            )
        }),
        (_('Şəkil'), {
            'fields': ('image', 'thumbnail'),
            'classes': ('collapse',),
            'description': mark_safe(
                'Bu bölmədə şəkil məlumatlarını daxil edin:<br>'
                '- <strong>Şəkil</strong>: Media elementi şəkil olduqda şəkil faylını yükləyin.<br>'
                '- <strong>Kiçik Şəkil</strong>: Şəklin kiçik versiyası (avtomatik yaradılır).'
            )
        }),
        (_('Video'), {
            'fields': ('video_file', 'video_url', 'video_thumbnail'),
            'classes': ('collapse',),
            'description': mark_safe(
                'Bu bölmədə video məlumatlarını daxil edin:<br>'
                '- <strong>Video Faylı</strong>: Yerli video faylını yükləyin (boş qala bilər).<br>'
                '- <strong>Video URL</strong>: YouTube və ya Vimeo linki (boş qala bilər).<br>'
                '- <strong>Video Kiçik Şəkli</strong>: Videonun kiçik şəkli (şəkil faylı yükləyin, boş qala bilər).'
            )
        }),
        (_('Məzmun'), {
            'fields': ('description', 'tags'),
            'description': mark_safe(
                'Bu bölmədə elementin məzmununu daxil edin:<br>'
                '- <strong>Təsvir</strong>: Element haqqında qısa məlumat (boş qala bilər).<br>'
                '- <strong>Etiketlər</strong>: Elementə aid etiketlər (vergüllə ayrılmış).'
            )
        }),
        (_('Parametrlər'), {
            'fields': ('date_taken', 'order', 'is_active'),
            'description': mark_safe(
                'Bu bölmədə elementin əlavə parametrlərini təyin edin:<br>'
                '- <strong>Çəkiliş Tarixi</strong>: Elementin çəkildiyi tarix (boş qala bilər).<br>'
                '- <strong>Sıralama</strong>: Elementlərin görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
                '- <strong>Aktivdir?</strong>: Elementin saytda görünməsi üçün "Aktiv" seçin.'
            )
        }),
    )

    def get_title(self, obj):
        return obj.__str__()
    get_title.short_description = _('Başlıq')

    def preview(self, obj):
        image = obj.get_display_image()
        if image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', image.url)
        return '-'
    preview.short_description = _('Ön Baxış')