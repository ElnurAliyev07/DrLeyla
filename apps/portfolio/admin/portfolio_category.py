from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import PortfolioCategory
from django.utils.text import slugify

@admin.register(PortfolioCategory)
class PortfolioCategoryAdmin(TranslatableAdmin):
    list_display = ['name', 'order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['translations__name', 'slug']
    list_editable = ['order', 'is_active']

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('name', 'description', 'slug'),
            'description': mark_safe(
                'Bu bölmədə portfel kateqoriyasının əsas məlumatlarını daxil edin:<br>'
                '- <strong>Ad</strong>: Kateqoriyanın adı (məsələn, "Estetik Cərrahiyyə").<br>'
                '- <strong>Təsvir</strong>: Kateqoriya haqqında qısa məlumat (boş qala bilər).<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).'
            )
        }),
        (_('Parametrlər'), {
            'fields': ('icon_class', 'color', 'order', 'is_active'),
            'description': mark_safe(
                'Bu bölmədə kateqoriyanın əlavə parametrlərini təyin edin:<br>'
                '- <strong>İkon Sinfi</strong>: Kateqoriya üçün ikon sinfi (məsələn, "bi-images").<br>'
                '- <strong>Rəng</strong>: Kateqoriya üçün heksadecimal rəng kodu (məsələn, "#2563eb").<br>'
                '- <strong>Sıralama</strong>: Kateqoriyaların görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
                '- <strong>Aktivdir?</strong>: Kateqoriyanın saytda görünməsi üçün "Aktiv" seçin.'
            )
        }),
    )

    def get_prepopulated_fields(self, request, obj=None):
        return {}