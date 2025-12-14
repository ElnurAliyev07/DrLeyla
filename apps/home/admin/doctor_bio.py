from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import DoctorBioHome

@admin.register(DoctorBioHome)
class DoctorBioHomeAdmin(TranslatableAdmin):
    list_display = (
        'title',
        'successful_operations', 'years_experience',
        'satisfaction_rate', 'is_active', 'created_at'
    )
    list_filter = ('is_active', 'created_at')
    search_fields = (
        'translations__title',
        'translations__short_bio',
        'translations__successful_operations_label'
    )

    fieldsets = (
        (_('Ümumi Məlumatlar'), {
            'description': mark_safe(
                'Bu bölmədə qeyri-çevrilən sahələri idarə edin:<br>'
                '- <strong>Hero Şəkli</strong>: Ana səhifədə görünəcək əsas şəkil (şəkil faylı yükləyin).<br>'
                '- <strong>İntro Video URL</strong>: YouTube və ya Vimeo linki (boş qala bilər).<br>'
                '- <strong>İntro Video Faylı</strong>: Yerli video faylı (boş qala bilər).<br>'
                '- <strong>Uğurlu Əməliyyatlar</strong>: Uğurla tamamlanmış əməliyyatların sayı (məsələn, 500).<br>'
                '- <strong>Təcrübə İlləri</strong>: Doktorun təcrübə müddəti (məsələn, 10 il).<br>'
                '- <strong>Məmnuniyyət Dərəcəsi</strong>: Xəstə məmnuniyyət faizi (məsələn, 98%).<br>'
                '- <strong>Aktivdir?</strong>: Məlumatın saytda görünməsi üçün "Aktiv" seçin.'
            ),
            'fields': (
                'hero_photo', 'intro_video_url', 'intro_video_file',
                'successful_operations', 'years_experience',
                'satisfaction_rate', 'is_active'
            )
        }),
        (_('Çevrilən Sahələr'), {
            'description': mark_safe(
                'Bu bölmədə çoxdilli sahələri daxil edin:<br>'
                '- <strong>Tam Ad</strong>: Doktorun tam adı (məsələn, "Dr. Leyla Jafarov").<br>'
                '- <strong>Peşəkar Başlıq</strong>: Doktorun peşəkar titulu (məsələn, "Estetik Cərrah").<br>'
                '- <strong>Qısa Bioqrafiya</strong>: Ana səhifə üçün qısa təsvir.<br>'
                '- <strong>Uğurlu Əməliyyat Etiketi</strong>: Uğurlu əməliyyatlar üçün etiket (məsələn, "Uğurlu Əməliyyat").<br>'
                '- <strong>Təcrübə İlləri Etiketi</strong>: Təcrübə illəri üçün etiket (məsələn, "İl Təcrübə").<br>'
                '- <strong>Məmnuniyyət Etiketi</strong>: Məmnuniyyət dərəcəsi üçün etiket (məsələn, "Məmnuniyyət").'
            ),
            'fields': (
                'title', 'short_bio',
                'successful_operations_label', 'years_experience_label',
                'satisfaction_rate_label'
            )
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('translations')
