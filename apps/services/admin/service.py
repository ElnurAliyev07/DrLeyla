from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin, TranslatableStackedInline
from ..models import Service, ServiceImage, ServiceFAQ

class ServiceImageInline(admin.TabularInline):
    model = ServiceImage
    extra = 1
    fields = ['image', 'caption', 'order', 'is_active']
    verbose_name = _('Xidmət Şəkli')
    verbose_name_plural = _('Xidmət Şəkilləri')

    def get_description(self):
        return mark_safe(
            'Bu bölmədə xidmət üçün əlavə şəkilləri daxil edin:<br>'
            '- <strong>Şəkil</strong>: Xidmətə aid şəkil faylı yükləyin.<br>'
            '- <strong>Başlıq</strong>: Şəklin qısa təsviri (boş qala bilər).<br>'
            '- <strong>Sıralama</strong>: Şəkillərin görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
            '- <strong>Aktivdir?</strong>: Şəklin saytda görünməsi üçün "Aktiv" seçin.'
        )

class ServiceFAQInline(TranslatableStackedInline):
    model = ServiceFAQ
    extra = 1
    fields = ['question', 'answer', 'order', 'is_active']
    verbose_name = _('Xidmət FAQ')
    verbose_name_plural = _('Xidmət FAQ-ları')

    def get_description(self):
        return mark_safe(
            'Bu bölmədə xidmətə aid tez-tez verilən sualları və cavablarını daxil edin:<br>'
            '- <strong>Sual</strong>: Müştərinin verə biləcəyi sual.<br>'
            '- <strong>Cavab</strong>: Suala verilən ətraflı cavab.<br>'
            '- <strong>Sıralama</strong>: Sualların görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
            '- <strong>Aktivdir?</strong>: Sualın saytda görünməsi üçün "Aktiv" seçin.'
        )

@admin.register(Service)
class ServiceAdmin(TranslatableAdmin):
    list_display = ['title', 'category_name', 'is_featured', 'is_active', 'created_at']
    list_filter = ['translations__category_name', 'is_featured', 'is_active', 'requires_consultation', 'created_at']
    search_fields = ['translations__title', 'translations__description', 'translations__category_name', 'translations__meta_title', 'translations__meta_description']
    list_editable = ['is_featured', 'is_active']
    inlines = [ServiceImageInline, ServiceFAQInline]

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': (
                'title',
                'category_name',
                'short_description',
                'description',
                'about_heading',
                'slug',
            ),
            'description': mark_safe(
                'Bu bölmədə xidmətin əsas məlumatlarını daxil edin:<br>'
                '- <strong>Başlıq</strong>: Xidmətin başlığı (məsələn, "Rinoplastika").<br>'
                '- <strong>Kateqoriya Adı</strong>: Xidmətin aid olduğu kateqoriya (məsələn, "Estetik Cərrahiyyə").<br>'
                '- <strong>Qısa Təsvir</strong>: Xidmətin qısa təsviri (300 simvol daxilində).<br>'
                '- <strong>Təsvir</strong>: Xidmətin ətraflı təsviri.<br>'
                '- <strong>Haqqında Başlıq</strong>: Xidmətin haqqında bölməsinin başlığı.<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).'
            )
        }),
        (_('Ətraflı Məlumatlar'), {
            'fields': (
                'procedure_details',
                'procedure_details_heading',
                'preparation_instructions',
                'preparation_instructions_heading',
                'recovery_information',
                'recovery_information_heading',
                'benefits',
                'benefits_heading',
                'risks_considerations',
                'risks_considerations_heading',
            ),
            'description': mark_safe(
                'Bu bölmədə xidmətin prosedur və qulluq detallarını daxil edin:<br>'
                '- <strong>Prosedur Detalları</strong>: Xidmətin icra detalları.<br>'
                '- <strong>Prosedur Detalları Başlığı</strong>: Prosedur detalları bölməsinin başlığı.<br>'
                '- <strong>Hazırlıq Təlimatları</strong>: Prosedurdan əvvəl hazırlıq təlimatları.<br>'
                '- <strong>Hazırlıq Təlimatları Başlığı</strong>: Hazırlıq təlimatları bölməsinin başlığı.<br>'
                '- <strong>Bərpa Məlumatları</strong>: Prosedurdan sonra bərpa prosesi haqqında məlumat.<br>'
                '- <strong>Bərpa Məlumatları Başlığı</strong>: Bərpa məlumatları bölməsinin başlığı.<br>'
                '- <strong>Faydalar</strong>: Xidmətin üstünlükləri.<br>'
                '- <strong>Faydalar Başlığı</strong>: Faydalar bölməsinin başlığı.<br>'
                '- <strong>Risklər və Mülahizələr</strong>: Xidmətin riskləri və mülahizələri.<br>'
                '- <strong>Risklər və Mülahizələr Başlığı</strong>: Risklər bölməsinin başlığı.'
            )
        }),
        (_('Media'), {
            'fields': (
                'featured_image',
                'logo',
                'video_url',
                'video_file',
                'video_heading',
                'gallery_heading',
            ),
            'description': mark_safe(
                'Bu bölmədə xidmət üçün media məzmununu daxil edin:<br>'
                '- <strong>Əsas Şəkil</strong>: Xidmətin əsas şəkli (şəkil faylı yükləyin).<br>'
                '- <strong>Loqo</strong>: Xidmət üçün loqo şəkli (300x300px tövsiyə olunur, sosial media üçün ehtiyat kimi istifadə olunur).<br>'
                '- <strong>Video URL</strong>: YouTube və ya Vimeo linki (boş qala bilər).<br>'
                '- <strong>Video Faylı</strong>: Yerli video faylı (boş qala bilər).<br>'
                '- <strong>Video Başlığı</strong>: Video bölməsinin başlığı.<br>'
                '- <strong>Galereya Başlığı</strong>: Şəkil galereyası bölməsinin başlığı.'
            )
        }),
        (_('Qiymət və Müddət'), {
            'fields': (
                'price_range',
                'duration',
            ),
            'description': mark_safe(
                'Bu bölmədə xidmətin qiymət və müddət detallarını daxil edin:<br>'
                '- <strong>Qiymət Aralığı</strong>: Xidmətin təxmini qiymət aralığı (məsələn, "1000-2000 AZN").<br>'
                '- <strong>Müddət</strong>: Xidmətin icra müddəti (məsələn, "2 saat").'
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
        (_('Parametrlər'), {
            'fields': (
                'is_featured',
                'is_active',
                'requires_consultation',
                'no_index',
                'no_follow',
            ),
            'description': mark_safe(
                'Bu bölmədə xidmətin əlavə parametrlərini təyin edin:<br>'
                '- <strong>Seçilmişdir?</strong>: Xidmətin saytda önə çıxarılmasını istəyirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>Aktivdir?</strong>: Xidmətin saytda görünməsi üçün "Aktiv" seçin.<br>'
                '- <strong>Məsləhətləşmə Tələb Olunur?</strong>: Xidmətin məsləhətləşmə tələb etdiyini göstərir.<br>'
                '- <strong>İndeks Etmə</strong>: Xidmətin axtarış sistemlərində indeks olunmasını istəmirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>İzləmə</strong>: Axtarış sistemlərinin xidmətin linklərini izləməsini istəmirsinizsə, bu seçimi aktiv edin.'
            )
        }),
    )

    def get_prepopulated_fields(self, request, obj=None):
        return {}