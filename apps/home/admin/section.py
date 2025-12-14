from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import Section

@admin.register(Section)
class SectionAdmin(TranslatableAdmin):
    list_display = ("title", "page_type", "is_active", "order")
    list_filter = ("page_type", "is_active")
    list_editable = ("is_active", "order")
    search_fields = ("translations__title", "translations__description")
    fieldsets = (
        (_('Bölmə Məlumatları'), {
            'description': mark_safe(
                _(
                    'Bu bölmədə saytın müxtəlif bölmələrini idarə edin:<br>'
                    '- <strong>Səhifə Tipi</strong>: Bölmənin hansı səhifəyə aid olduğunu seçin (məsələn, "Xidmətlərimiz").<br>'
                    '- <strong>Başlıq</strong>: Bölmənin başlığı (məsələn, "Xidmətlərimiz").<br>'
                    '- <strong>Açıqlama</strong>: Bölmənin qısa təsviri (boş qala bilər).<br>'
                    '- <strong>Aktivdir?</strong>: Bölmənin saytda görünməsi üçün "Aktiv" seçin.<br>'
                    '- <strong>Sıralama</strong>: Bölmələrin görünmə sırası (kiçik rəqəm daha yuxarıda görünər).'
                )
            ),
            'fields': ("page_type", "title", "description", "is_active", "order")
        }),
    )