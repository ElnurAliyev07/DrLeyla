from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin, TranslatableStackedInline
from ..models import PortfolioItem, PortfolioImage, PortfolioReview

class PortfolioImageInline(admin.TabularInline):
    model = PortfolioImage
    extra = 1
    fields = ['image', 'caption', 'image_type', 'order', 'is_active']
    verbose_name = _('Portfel Şəkli')
    verbose_name_plural = _('Portfel Şəkilləri')

    def get_description(self):
        return mark_safe(
            'Bu bölmədə portfel elementi üçün əlavə şəkilləri daxil edin:<br>'
            '- <strong>Şəkil</strong>: Əlavə şəkil faylı yükləyin.<br>'
            '- <strong>Başlıq</strong>: Şəklin qısa təsviri (boş qala bilər).<br>'
            '- <strong>Şəkil Tipi</strong>: Şəklin növü (Əvvəl, Sonra, Prosedur zamanı, Detal və ya Fərqli Bucaq).<br>'
            '- <strong>Sıralama</strong>: Şəkillərin görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
            '- <strong>Aktivdir?</strong>: Şəklin saytda görünməsi üçün "Aktiv" seçin.'
        )

class PortfolioReviewInline(TranslatableStackedInline):
    model = PortfolioReview
    extra = 0
    fields = ['patient_name', 'review_text', 'rating', 'is_verified', 'is_active']
    verbose_name = _('Portfel Rəyi')
    verbose_name_plural = _('Portfel Rəyləri')

    def get_description(self):
        return mark_safe(
            'Bu bölmədə portfel elementi üçün pasiyent rəylərini daxil edin:<br>'
            '- <strong>Pasyentin Adı</strong>: Pasyentin adı və ya anonim təxəllüsü.<br>'
            '- <strong>Rəy Mətni</strong>: Pasyentin rəy mətni.<br>'
            '- <strong>Reytinq</strong>: Pasyentin verdiyi ulduz reytinqi (1-5 arasında).<br>'
            '- <strong>Təsdiqlənib?</strong>: Rəyin orijinallığının təsdiqləndiyini göstərir.<br>'
            '- <strong>Aktivdir?</strong>: Rəyin saytda görünməsi üçün "Aktiv" seçin.'
        )

@admin.register(PortfolioItem)
class PortfolioItemAdmin(TranslatableAdmin):
    list_display = ['title', 'category', 'procedure_date', 'is_featured', 'patient_consent', 'is_active']
    list_filter = ['category', 'is_featured', 'is_active', 'patient_consent', 'procedure_date', 
                   'satisfaction_rating', 'healing_quality']
    search_fields = ['translations__title', 'translations__description', 'translations__meta_title', 
                     'translations__meta_description', 'tags__name']
    list_editable = ['is_featured', 'is_active']
    inlines = [PortfolioImageInline, PortfolioReviewInline]

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('title', 'category', 'description', 'slug'),
            'description': mark_safe(
                'Bu bölmədə portfel elementinin əsas məlumatlarını daxil edin:<br>'
                '- <strong>Başlıq</strong>: Prosedurun başlığı (məsələn, "Rinoplastika Nəticəsi").<br>'
                '- <strong>Kateqoriya</strong>: Prosedurun aid olduğu kateqoriyanı seçin.<br>'
                '- <strong>Təsvir</strong>: Prosedur haqqında qısa məlumat (boş qala bilər).<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).'
            )
        }),
        (_('Şəkillər'), {
            'fields': ('before_image', 'after_image', 'logo'),
            'description': mark_safe(
                'Bu bölmədə prosedur üçün şəkilləri daxil edin:<br>'
                '- <strong>Əvvəl Şəkli</strong>: Prosedurdan əvvəl çəkilmiş şəkil.<br>'
                '- <strong>Sonra Şəkli</strong>: Prosedurdan sonra çəkilmiş şəkil.<br>'
                '- <strong>Loqo</strong>: Xidmət üçün loqo şəkli (300x300px tövsiyə olunur, sosial media üçün ehtiyat kimi istifadə olunur).'
            )
        }),
        (_('Video Məzmunu'), {
            'fields': ('video_url', 'video_file', 'video_thumbnail'),
            'description': mark_safe(
                'Bu bölmədə prosedur üçün video məzmununu daxil edin:<br>'
                '- <strong>Video URL</strong>: YouTube və ya Vimeo linki (boş qala bilər).<br>'
                '- <strong>Video Faylı</strong>: Yerli video faylı (boş qala bilər).<br>'
                '- <strong>Video Kiçik Şəkli</strong>: Videonun kiçik şəkli (şəkil faylı yükləyin, boş qala bilər).'
            )
        }),
        (_('Prosedur Məlumatları'), {
            'fields': ('procedure_details', 'procedure_date', 'duration', 'recovery_time'),
            'description': mark_safe(
                'Bu bölmədə prosedurun detallarını daxil edin:<br>'
                '- <strong>Prosedur Detalları</strong>: Prosedurun texniki detalları.<br>'
                '- <strong>Prosedur Tarixi</strong>: Prosedurun icra olunduğu tarix.<br>'
                '- <strong>Prosedur Müddəti</strong>: Prosedurun müddəti (məsələn, "2 saat").<br>'
                '- <strong>Bərpa Müddəti</strong>: Pasyentin bərpa müddəti (məsələn, "1-2 həftə").'
            )
        }),
        (_('Pasyent Məlumatları'), {
            'fields': ('patient_age_range', 'patient_gender', 'patient_story', 'show_patient_info'),
            'description': mark_safe(
                'Bu bölmədə anonim pasyent məlumatlarını daxil edin:<br>'
                '- <strong>Pasyentin Yaş Aralığı</strong>: Pasyentin yaş aralığı (məsələn, "25-30").<br>'
                '- <strong>Pasyentin Cinsi</strong>: Pasyentin cinsi (Kişi, Qadın, Digər).<br>'
                '- <strong>Pasyent Hekayəsi</strong>: Pasyentin anonim hekayəsi və ya rəyi.<br>'
                '- <strong>Pasyent Məlumatlarını Göstər</strong>: Pasyent məlumatlarının saytda görünməsi üçün "Aktiv" seçin.'
            )
        }),
        (_('Nəticələr və Reytinq'), {
            'fields': ('satisfaction_rating', 'healing_quality', 'tags'),
            'description': mark_safe(
                'Bu bölmədə pasyentin nəticələri və reytinqini daxil edin:<br>'
                '- <strong>Pasyent Məmnuniyyəti</strong>: Pasyentin verdiyi ulduz reytinqi (1-5 arasında).<br>'
                '- <strong>Bərpa Keyfiyyəti</strong>: Bərpa prosesinin keyfiyyəti (Əla, Yaxşı, Orta).<br>'
                '- <strong>Etiketlər</strong>: Prosedura aid etiketlər (məsələn, burun, rinoplastika, estetik).'
            )
        }),
        (_('SEO Parametrləri'), {
            'fields': (
                'meta_title',
                'meta_description',
                'meta_keywords',
                'og_title',
                'og_description',
                'og_image',
                'twitter_title',
                'twitter_description',
                'twitter_image',
            ),
            'description': mark_safe(
                'Bu bölmədə SEO və sosial media parametrlərini daxil edin:<br>'
                '- <strong>Meta Başlığı</strong>: Axtarış sistemləri üçün başlıq (50-60 simvol tövsiyə olunur).<br>'
                '- <strong>Meta Təsviri</strong>: Axtarış sistemləri üçün təsvir (150-160 simvol tövsiyə olunur).<br>'
                '- <strong>Meta Açar Sözlər</strong>: Axtarış sistemləri üçün açar sözlər (vergüllə ayrılmış).<br>'
                '- <strong>OG Başlığı</strong>: Sosial mediada paylaşım üçün başlıq.<br>'
                '- <strong>OG Təsviri</strong>: Sosial mediada paylaşım üçün təsvir.<br>'
                '- <strong>OG Şəkli</strong>: Sosial mediada paylaşım üçün şəkil (1200x630px tövsiyə olunur).<br>'
                '- <strong>Twitter Başlığı</strong>: Twitter paylaşımı üçün başlıq.<br>'
                '- <strong>Twitter Təsviri</strong>: Twitter paylaşımı üçün təsvir.<br>'
                '- <strong>Twitter Şəkli</strong>: Twitter paylaşımı üçün şəkil (1200x628px tövsiyə olunur).'
            )
        }),
        (_('Məxfilik və Razılıq'), {
            'fields': ('patient_consent', 'consent_date'),
            'classes': ('collapse',),
            'description': mark_safe(
                'Bu bölmədə pasyentin razılıq məlumatlarını daxil edin:<br>'
                '- <strong>Pasyent Razılığı</strong>: Pasyentin şəkillərin istifadəsinə razılıq verdiyini göstərir.<br>'
                '- <strong>Razılıq Tarixi</strong>: Pasyentin razılıq verdiyi tarix.'
            )
        }),
        (_('Parametrlər'), {
            'fields': ('is_featured', 'is_active', 'no_index', 'no_follow'),
            'description': mark_safe(
                'Bu bölmədə portfel elementinin əlavə parametrlərini təyin edin:<br>'
                '- <strong>Seçilmişdir?</strong>: Elementin saytda önə çıxarılmasını istəyirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>Aktivdir?</strong>: Elementin saytda görünməsi üçün "Aktiv" seçin.<br>'
                '- <strong>İndeks Etmə</strong>: Elementin axtarış sistemlərində indeks olunmasını istəmirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>İzləmə</strong>: Axtarış sistemlərinin elementin linklərini izləməsini istəmirsinizsə, bu seçimi aktiv edin.'
            )
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('category').prefetch_related('tags')