from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import Review

@admin.register(Review)
class ReviewAdmin(TranslatableAdmin):
    list_display = ('patient_name', 'rating', 'is_featured', 'is_active', 'created_at')
    list_filter = ('is_featured', 'is_active', 'created_at')
    search_fields = ('translations__patient_name', 'translations__review_text', 'translations__patient_location')
    fieldsets = (
        (_('Ümumi Məlumatlar'), {
            'description': mark_safe(
                'Bu bölmədə rəy məlumatlarını idarə edin:<br>'
                '- <strong>Xəstə Şəkli</strong>: Xəstənin şəkli (şəkil faylı yükləyin, boş qala bilər).<br>'
                '- <strong>Reytinq</strong>: Xəstənin verdiyi qiymət (1-dən 5-ə qədər).<br>'
                '- <strong>Seçilmişdir?</strong>: Rəyin saytda önə çıxarılmasını istəyirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>Aktivdir?</strong>: Rəyin saytda görünməsi üçün "Aktiv" seçin.'
            ),
            'fields': ('photo', 'rating', 'is_featured', 'is_active')
        }),
        (_('Çevrilən Sahələr'), {
            'description': mark_safe(
                'Bu bölmədə çoxdilli sahələri daxil edin:<br>'
                '- <strong>Xəstə Adı</strong>: Rəyi verən xəstənin adı (məsələn, "Aygün Məmmədova").<br>'
                '- <strong>Xəstə Məkanı</strong>: Xəstənin yerləşdiyi şəhər/ölkə (məsələn, "Bakı, Azərbaycan", boş qala bilər).<br>'
                '- <strong>Rəy Mətni</strong>: Xəstənin rəy mətni.<br>'
                '- <strong>Bölmə Başlığı</strong>: Rəylər bölməsinin başlığı (məsələn, "Xəstə Rəyləri").<br>'
                '- <strong>Bölmə Təsviri</strong>: Rəylər bölməsinin qısa təsviri (məsələn, "Xəstələrimizin təcrübələri").'
            ),
            'fields': ('patient_name', 'patient_location', 'review_text', 'section_title', 'section_description')
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('translations')