from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from django.utils.html import format_html
from parler.admin import TranslatableAdmin
from ..models import MediaAlbum, MediaItem

class MediaItemInline(admin.TabularInline):
    model = MediaItem
    extra = 0
    fields = ['get_title', 'media_type', 'image', 'video_url', 'order', 'is_active', 'preview']
    readonly_fields = ['thumbnail', 'get_title', 'preview']
    verbose_name = _('Media Elementi')
    verbose_name_plural = _('Media Elementləri')

    def get_title(self, obj):
        return obj.__str__()
    get_title.short_description = _('Başlıq')

    def preview(self, obj):
        image = obj.get_display_image()
        if image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', image.url)
        return '-'
    preview.short_description = _('Ön Baxış')

@admin.register(MediaAlbum)
class MediaAlbumAdmin(TranslatableAdmin):
    list_display = ['get_title', 'category', 'date_created', 'get_media_count', 'is_featured', 'is_active']
    list_filter = ['category', 'is_featured', 'is_active', 'date_created']
    search_fields = ['translations__title', 'translations__description']
    list_editable = ['is_featured', 'is_active']
    date_hierarchy = 'date_created'
    inlines = [MediaItemInline]

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('title', 'slug', 'category'),
            'description': mark_safe(
                'Bu bölmədə media albomunun əsas məlumatlarını daxil edin:<br>'
                '- <strong>Başlıq</strong>: Albomun başlığı (məsələn, "Rinoplastika Nəticələri 2023").<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).<br>'
                '- <strong>Kateqoriya</strong>: Albomun aid olduğu kateqoriyanı seçin.'
            )
        }),
        (_('Məzmun'), {
            'fields': ('description', 'cover_image'),
            'description': mark_safe(
                'Bu bölmədə albomun məzmununu daxil edin:<br>'
                '- <strong>Təsvir</strong>: Albom haqqında qısa məlumat (boş qala bilər).<br>'
                '- <strong>Örtük Şəkli</strong>: Albomun əsas şəkli (şəkil faylı yükləyin).'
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
            'fields': ('date_created', 'is_featured', 'is_active', 'order', 'no_index', 'no_follow'),
            'description': mark_safe(
                'Bu bölmədə albomun əlavə parametrlərini təyin edin:<br>'
                '- <strong>Yaradılma Tarixi</strong>: Albomun yaradıldığı tarix.<br>'
                '- <strong>Seçilmişdir?</strong>: Albomun saytda önə çıxarılmasını istəyirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>Aktivdir?</strong>: Albomun saytda görünməsi üçün "Aktiv" seçin.<br>'
                '- <strong>Sıralama</strong>: Albomların görünmə sırası (kiçik rəqəm daha yuxarıda görünər).<br>'
                '- <strong>İndeks Etmə</strong>: Albomun axtarış sistemlərində indeks olunmasını istəmirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>İzləmə</strong>: Axtarış sistemlərinin albomun linklərini izləməsini istəmirsinizsə, bu seçimi aktiv edin.'
            )
        }),
    )

    def get_title(self, obj):
        return obj.safe_translation_getter('title', default='Başlıqsız Albom')
    get_title.short_description = _('Başlıq')

    def get_media_count(self, obj):
        return obj.get_media_count()
    get_media_count.short_description = _('Media Elementləri')

    def get_prepopulated_fields(self, request, obj=None):
        return {}