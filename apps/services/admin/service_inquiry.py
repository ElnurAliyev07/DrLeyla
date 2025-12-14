from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from ..models import ServiceInquiry

@admin.register(ServiceInquiry)
class ServiceInquiryAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'service', 'email', 'phone', 'status', 'created_at']
    list_filter = ['status', 'service', 'privacy_consent', 'created_at']
    search_fields = ['full_name', 'email', 'phone', 'service__translations__title']
    list_editable = ['status']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        (_('Əlaqə Məlumatları'), {
            'fields': ('full_name', 'email', 'phone', 'age'),
            'description': mark_safe(
                'Bu bölmədə sorğunun əlaqə məlumatlarını daxil edin:<br>'
                '- <strong>Tam Ad</strong>: Sorğu göndərən şəxsin tam adı.<br>'
                '- <strong>E-poçt</strong>: Şəxsin e-poçt ünvanı.<br>'
                '- <strong>Telefon</strong>: Şəxsin əlaqə telefonu.<br>'
                '- <strong>Yaş</strong>: Şəxsin yaşı (boş qala bilər).'
            )
        }),
        (_('Xidmət və Görüş'), {
            'fields': ('service', 'preferred_date', 'preferred_time', 'message'),
            'description': mark_safe(
                'Bu bölmədə xidmət və görüş detallarını daxil edin:<br>'
                '- <strong>Xidmət</strong>: Sorğunun aid olduğu xidməti seçin.<br>'
                '- <strong>Tercih Edilən Tarix</strong>: Müştərinin görüş üçün tercih etdiyi tarix.<br>'
                '- <strong>Tercih Edilən Vaxt</strong>: Müştərinin görüş üçün tercih etdiyi vaxt.<br>'
                '- <strong>Mesaj</strong>: Müştərinin əlavə sualları və ya şərhləri.'
            )
        }),
        (_('Tibbi Məlumatlar'), {
            'fields': ('medical_conditions', 'medications', 'allergies'),
            'classes': ('collapse',),
            'description': mark_safe(
                'Bu bölmədə müştərinin tibbi məlumatlarını daxil edin:<br>'
                '- <strong>Tibbi Vəziyyətlər</strong>: Müştərinin tibbi vəziyyətləri (boş qala bilər).<br>'
                '- <strong>Dərmanlar</strong>: Müştərinin hazırda istifadə etdiyi dərmanlar (boş qala bilər).<br>'
                '- <strong>Allergiyalar</strong>: Müştərinin allergiyaları (boş qala bilər).'
            )
        }),
        (_('Razılıq və Status'), {
            'fields': ('privacy_consent', 'marketing_consent', 'status', 'notes'),
            'description': mark_safe(
                'Bu bölmədə razılıq və sorğu statusunu daxil edin:<br>'
                '- <strong>Məxfilik Razılığı</strong>: Müştərinin məlumatlarının işlənməsinə razılığı.<br>'
                '- <strong>Marketinq Razılığı</strong>: Müştərinin marketinq məqsədləri üçün razılığı.<br>'
                '- <strong>Status</strong>: Sorğunun cari statusu (Yeni, Əlaqə Saxlanılıb, Planlaşdırılıb, Tamamlanıb, Ləğv Edilib).<br>'
                '- <strong>Qeydlər</strong>: Daxili qeydlər və ya şərhlər.'
            )
        }),
        (_('Vaxt Qeydləri'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
            'description': mark_safe(
                'Bu bölmədə sorğunun yaradılma və yenilənmə tarixləri göstərilir:<br>'
                '- <strong>Yaradılma Tarixi</strong>: Sorğunun yaradıldığı tarix (avtomatik doldurulur).<br>'
                '- <strong>Yenilənmə Tarixi</strong>: Sorğunun son yeniləndiyi tarix (avtomatik doldurulur).'
            )
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('service')