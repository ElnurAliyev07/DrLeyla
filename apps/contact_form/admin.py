from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from .models import ContactSubmission

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'inquiry_type', 'status', 'created_at']
    list_filter = ['inquiry_type', 'status', 'created_at', 'privacy_consent']
    search_fields = ['full_name', 'email', 'subject', 'message']
    readonly_fields = ['ip_address', 'user_agent', 'created_at', 'updated_at']

    fieldsets = (
        (_('Əlaqə Məlumatları'), {
            'fields': ('full_name', 'email', 'phone'),
            'description': mark_safe(
                'Bu bölmədə sorğu göndərən şəxsin əlaqə məlumatlarını daxil edin:<br>'
                '- <strong>Tam Ad</strong>: Sorğu göndərən şəxsin tam adı.<br>'
                '- <strong>E-poçt</strong>: Şəxsin e-poçt ünvanı.<br>'
                '- <strong>Telefon</strong>: Şəxsin əlaqə telefonu (+999999999 formatında, 9-15 rəqəm).'
            )
        }),
        (_('Sorğu Detalları'), {
            'fields': ('inquiry_type', 'subject', 'message', 'preferred_date', 'preferred_time'),
            'description': mark_safe(
                'Bu bölmədə sorğunun detallarını daxil edin:<br>'
                '- <strong>Sorğu Tipi</strong>: Sorğunun növü (Görüş Sorğusu, Məsləhətləşmə, Ümumi Məlumat, Təcili və ya Digər).<br>'
                '- <strong>Mövzu</strong>: Sorğunun mövzusu.<br>'
                '- <strong>Mesaj</strong>: Şəxsin göndərdiyi mesaj mətni.<br>'
                '- <strong>Tercih Edilən Tarix</strong>: Görüş üçün tercih edilən tarix (boş qala bilər).<br>'
                '- <strong>Tercih Edilən Vaxt</strong>: Görüş üçün tercih edilən vaxt (boş qala bilər).'
            )
        }),
        (_('Razılıq'), {
            'fields': ('privacy_consent', 'marketing_consent'),
            'description': mark_safe(
                'Bu bölmədə razılıq məlumatlarını daxil edin:<br>'
                '- <strong>Məxfilik Razılığı</strong>: Şəxsin məlumatlarının işlənməsinə razılığı.<br>'
                '- <strong>Marketinq Razılığı</strong>: Şəxsin marketinq məqsədləri üçün razılığı.'
            )
        }),
        (_('Status və Qeydlər'), {
            'fields': ('status', 'admin_notes'),
            'description': mark_safe(
                'Bu bölmədə sorğunun statusunu və qeydlərini daxil edin:<br>'
                '- <strong>Status</strong>: Sorğunun cari statusu (Yeni, Oxunub, Cavablandırılıb, Bağlanıb).<br>'
                '- <strong>Admin Qeydləri</strong>: Daxili qeydlər və ya şərhlər.'
            )
        }),
        (_('Sistem Məlumatları'), {
            'fields': ('ip_address', 'user_agent', 'created_at', 'updated_at'),
            'classes': ('collapse',),
            'description': mark_safe(
                'Bu bölmədə sistem məlumatları göstərilir:<br>'
                '- <strong>IP Ünvanı</strong>: Sorğunun göndərildiyi IP ünvanı (avtomatik doldurulur).<br>'
                '- <strong>User Agent</strong>: İstifadəçinin brauzer məlumatları (avtomatik doldurulur).<br>'
                '- <strong>Yaradılma Tarixi</strong>: Sorğunun yaradıldığı tarix (avtomatik doldurulur).<br>'
                '- <strong>Yenilənmə Tarixi</strong>: Sorğunun son yeniləndiyi tarix (avtomatik doldurulur).'
            )
        }),
    )