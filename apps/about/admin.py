from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from .models import DoctorBioAbout, Certificate, FAQ, AboutSection

@admin.register(DoctorBioAbout)
class DoctorBioAboutAdmin(TranslatableAdmin):
    list_display = (
        'full_name', 'professional_title', 'email',
        'is_active', 'created_at'
    )
    list_filter = ('is_active', 'created_at')
    search_fields = (
        'translations__full_name',
        'translations__professional_title',
        'email'
    )

    fieldsets = (
        (_('Ümumi Məlumatlar'), {
            'description': mark_safe(
                'Bu bölmədə əlaqə məlumatları, şəkillər və faylları idarə edin:<br>'
                '- <strong>Profil Şəkli</strong>: Haqqında səhifəsində görünəcək şəkil (şəkil faylı yükləyin).<br>'
                '- <strong>CV Faylı</strong>: Doktorun CV faylı (PDF və ya digər formatda, boş qala bilər).<br>'
                '- <strong>E-poçt</strong>: Doktorun əlaqə e-poçtu (boş qala bilər).<br>'
                '- <strong>Aktivdir?</strong>: Məlumatın saytda görünməsi üçün "Aktiv" seçin.'
            ),
            'fields': (
                'profile_photo', 'cv_file', 'email', 'is_active'
            )
        }),
        (_('Çevrilən Sahələr'), {
            'description': mark_safe(
                'Bu bölmədə çoxdilli sahələri daxil edin:<br>'
                '- <strong>Tam Ad</strong>: Doktorun tam adı (məsələn, "Dr. Leyla Jafarov").<br>'
                '- <strong>Peşəkar Başlıq</strong>: Doktorun peşəkar titulu (məsələn, "Estetik Cərrah").<br>'
                '- <strong>Qısa Bioqrafiya</strong>: Haqqında səhifəsi üçün qısa təsvir.<br>'
                '- <strong>Tam Bioqrafiya</strong>: Ətraflı bioqrafiya mətni.<br>'
                '- <strong>Təhsil</strong>: Doktorun təhsil məlumatları.<br>'
                '- <strong>Təhsil Etiketi</strong>: Təhsil bölməsi üçün etiket (məsələn, "Təhsil").<br>'
                '- <strong>Peşəkar Təcrübə</strong>: Doktorun iş təcrübəsi.<br>'
                '- <strong>Peşəkar Təcrübə Etiketi</strong>: Təcrübə bölməsi üçün etiket (məsələn, "Peşə Təcrübəsi").<br>'
                '- <strong>İxtisaslar</strong>: Doktorun ixtisas sahələri.<br>'
                '- <strong>İxtisaslar Etiketi</strong>: İxtisaslar bölməsi üçün etiket (məsələn, "İxtisaslar").<br>'
                '- <strong>Nailiyyətlər</strong>: Doktorun nailiyyətləri və mükafatları.<br>'
                '- <strong>Nailiyyətlər Etiketi</strong>: Nailiyyətlər bölməsi üçün etiket (məsələn, "Nailiyyətlər və Mükafatlar").<br>'
                '- <strong>CV Etiketi</strong>: CV bölməsi üçün etiket (məsələn, "CV").'
            ),
            'fields': (
                'full_name', 'professional_title', 'short_bio', 'full_bio',
                'education', 'education_label',
                'professional_experience', 'professional_experience_label',
                'specializations', 'specializations_label',
                'achievements', 'achievements_label',
                'cv_label'
            )
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('translations')
    

@admin.register(Certificate)
class CertificateAdmin(TranslatableAdmin):
    list_display = ['title', 'institution', 'date_obtained', 'is_featured', 'order', 'is_active']
    list_filter = ['is_featured', 'is_active', 'date_obtained']
    search_fields = ['translations__title', 'translations__institution']
    list_editable = ['is_featured', 'order', 'is_active']
    fieldsets = (
        (_('Sertifikat Məlumatları'), {
            'description': mark_safe(
                'Bu bölmədə sertifikat məlumatlarını daxil edin:<br>'
                '- <strong>Başlıq</strong>: Sertifikatın adı (məsələn, "Rinoplastika üzrə Sertifikat").<br>'
                '- <strong>Təşkilat</strong>: Sertifikatı verən təşkilatın adı (məsələn, "Beynəlxalq Tibb Assosiasiyası").<br>'
                '- <strong>Təsvir</strong>: Sertifikat haqqında qısa məlumat (boş qala bilər).<br>'
                '- <strong>Sertifikat Şəkli</strong>: Sertifikatın şəkli (şəkil faylı yükləyin).<br>'
                '- <strong>Əldə Edilmə Tarixi</strong>: Sertifikatın alındığı tarix (məsələn, "2023-01-15").<br>'
                '- <strong>Seçilmişdir?</strong>: Sertifikatın saytda önə çıxarılmasını istəyirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>Sıralama</strong>: Sertifikatların görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
                '- <strong>Aktivdir?</strong>: Sertifikatın saytda görünməsi üçün "Aktiv" seçin.'
            ),
            'fields': (
                'title', 'institution', 'description',
                'certificate_image', 'date_obtained',
                'is_featured', 'order', 'is_active'
            )
        }),
    )
    

@admin.register(FAQ)
class FAQAdmin(TranslatableAdmin):
    list_display = ('question', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('translations__question', 'translations__answer')

    fieldsets = (
        (_('Ümumi Məlumatlar'), {
            'description': mark_safe(
                'Bu bölmədə FAQ statusunu idarə edin:<br>'
                '- <strong>Aktivdir?</strong>: Sualın saytda görünməsi üçün "Aktiv" seçin.'
            ),
            'fields': ('is_active',)
        }),
        (_('Çevrilən Sahələr'), {
            'description': mark_safe(
                'Bu bölmədə çoxdilli sahələri daxil edin:<br>'
                '- <strong>Bölmə Başlığı</strong>: FAQ bölməsinin başlığı (məsələn, "Tez-tez Verilən Suallar").<br>'
                '- <strong>Bölmə Təsviri</strong>: FAQ bölməsinin qısa təsviri (məsələn, "Xidmətlərimizlə bağlı ümumi suallar").<br>'
                '- <strong>Sual</strong>: Xəstələrin tez-tez verdiyi sual (məsələn, "Rinoplastika nə qədər vaxt aparır?").<br>'
                '- <strong>Cavab</strong>: Sualın ətraflı cavabı.'
            ),
            'fields': ('title', 'description', 'question', 'answer')
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('translations')
    

@admin.register(AboutSection)
class AboutSectionAdmin(TranslatableAdmin):
    list_display = ('phone_number',)
    fieldsets = (
        ('Ümumi məlumatlar', {
            'fields': ('phone_number',)
        }),
        ('Tərcümə oluna bilən məlumatlar', {
            'fields': (
                'time_for_meet_title',
                'monday_friday_label',
                'monday_friday_time',
                'saturday_sunday_label',
                'saturday_sunday_time',
                'emergency_care_title',
                'about_me_label',
                'journey_title',
                'description1',
                'description2',
                'send_message_button',
            )
        }),
    )
