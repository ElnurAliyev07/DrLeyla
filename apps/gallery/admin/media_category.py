from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import MediaCategory

@admin.register(MediaCategory)
class MediaCategoryAdmin(TranslatableAdmin):
    list_display = ['get_name', 'slug', 'order', 'is_active', 'get_album_count']
    list_filter = ['is_active', 'created_at']
    search_fields = ['translations__name', 'translations__description', 'slug']
    list_editable = ['order', 'is_active']

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('name', 'description', 'slug'),
            'description': mark_safe(
                'Bu bölmədə media kateqoriyasının əsas məlumatlarını daxil edin:<br>'
                '- <strong>Ad</strong>: Kateqoriyanın adı (məsələn, "Rinoplastika Şəkilləri").<br>'
                '- <strong>Təsvir</strong>: Kateqoriya haqqında qısa məlumat (boş qala bilər).<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).'
            )
        }),
        (_('Parametrlər'), {
            'fields': ('icon', 'order', 'is_active'),
            'description': mark_safe(
                'Bu bölmədə kateqoriyanın əlavə parametrlərini təyin edin:<br>'
                '- <strong>İkon</strong>: Kateqoriya üçün ikon sinfi (məsələn, "fas fa-folder").<br>'
                '- <strong>Sıralama</strong>: Kateqoriyaların görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
                '- <strong>Aktivdir?</strong>: Kateqoriyanın saytda görünməsi üçün "Aktiv" seçin.'
            )
        }),
    )

    def get_name(self, obj):
        return obj.safe_translation_getter('name', default='Adsız Kateqoriya')
    get_name.short_description = _('Ad')

    def get_album_count(self, obj):
        return obj.get_album_count()
    get_album_count.short_description = _('Albomlar')

    def get_prepopulated_fields(self, request, obj=None):
        return {}