from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import BlogPost, BlogComment
from django.utils.text import slugify

class BlogCommentInline(admin.TabularInline):
    model = BlogComment
    extra = 0
    fields = ['name', 'email', 'content', 'is_approved', 'created_at']
    readonly_fields = ['created_at']
    verbose_name = _('Bloq Şərhi')
    verbose_name_plural = _('Bloq Şərhləri')

@admin.register(BlogPost)
class BlogPostAdmin(TranslatableAdmin):
    list_display = ['title', 'category', 'status', 'is_published', 'is_featured', 'views_count', 'published_at']
    list_filter = ['status', 'is_published', 'is_featured', 'category', 'created_at']
    search_fields = ['translations__title', 'translations__excerpt', 'translations__content']
    date_hierarchy = 'published_at'
    filter_horizontal = ['tags']
    inlines = [BlogCommentInline]

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('title', 'slug', 'category'),
            'description': mark_safe(
                'Bu bölmədə bloq yazısının əsas məlumatlarını daxil edin:<br>'
                '- <strong>Başlıq</strong>: Yazının başlığı (məsələn, "Rinoplastika Haqqında Hər Şey").<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).<br>'
                '- <strong>Kateqoriya</strong>: Yazının aid olduğu kateqoriyanı seçin.'
            )
        }),
        (_('Məzmun'), {
            'fields': ('excerpt', 'content'),
            'description': mark_safe(
                'Bu bölmədə bloq yazısının məzmununu daxil edin:<br>'
                '- <strong>Ön Baxış</strong>: Yazının qısa təsviri (ön baxış üçün istifadə olunur).<br>'
                '- <strong>Məzmun</strong>: Yazının tam mətni.'
            )
        }),
        (_('Media'), {
            'fields': ('featured_image', 'thumbnail'),
            'description': mark_safe(
                'Bu bölmədə bloq yazısı üçün şəkilləri əlavə edin:<br>'
                '- <strong>Əsas Şəkil</strong>: Yazının əsas şəkli (şəkil faylı yükləyin).<br>'
                '- <strong>Kiçik Şəkil</strong>: Yazının kiçik şəkli (avtomatik yaradılır, dəyişdirilə bilər).'
            )
        }),
        (_('Analitika'), {
            'fields': ('views_count', 'reading_time', 'published_at'),
            'classes': ('collapse',),
            'description': mark_safe(
                'Bu bölmədə yazının analitik məlumatlarını idarə edin:<br>'
                '- <strong>Baxış Sayı</strong>: Yazıya baxışların sayı (avtomatik artır).<br>'
                '- <strong>Oxuma Müddəti</strong>: Yazının təxmini oxunma müddəti (dəqiqələrlə, avtomatik hesablanır).<br>'
                '- <strong>Nəşr Tarixi</strong>: Yazının nəşr olunduğu tarix (nəşr edildikdə avtomatik təyin olunur).'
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
            'fields': ('tags', 'status', 'is_published', 'is_featured', 'no_index', 'no_follow'),
            'description': mark_safe(
                'Bu bölmədə yazının əlavə parametrlərini təyin edin:<br>'
                '- <strong>Etiketlər</strong>: Yazıya aid etiketləri seçin.<br>'
                '- <strong>Status</strong>: Yazının statusu (Qaralama, Nəşr edilmiş, Arxivləşdirilmiş).<br>'
                '- <strong>Nəşr Edilib?</strong>: Yazının saytda görünməsi üçün "Aktiv" seçin.<br>'
                '- <strong>Seçilmişdir?</strong>: Yazının önə çıxarılmasını istəyirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>İndeks Etmə</strong>: Yazının axtarış sistemlərində indeks olunmasını istəmirsinizsə, bu seçimi aktiv edin.<br>'
                '- <strong>İzləmə</strong>: Axtarış sistemlərinin yazının linklərini izləməsini istəmirsinizsə, bu seçimi aktiv edin.'
            )
        }),
    )

    actions = ['make_published', 'make_draft', 'calculate_reading_times']

    def get_prepopulated_fields(self, request, obj=None):
        return {}

    def save_model(self, request, obj, form, change):
        if not obj.slug:
            title = obj.safe_translation_getter('title', default='untitled')
            obj.slug = slugify(title)
        super().save_model(request, obj, form, change)
        obj.calculate_reading_time()

    def make_published(self, request, queryset):
        queryset.update(is_published=True, status='published')
    make_published.short_description = _("Seçilmiş yazıları nəşr et")

    def make_draft(self, request, queryset):
        queryset.update(is_published=False, status='draft')
    make_draft.short_description = _("Seçilmiş yazıları qaralama et")

    def calculate_reading_times(self, request, queryset):
        for post in queryset:
            post.calculate_reading_time()
    calculate_reading_times.short_description = _("Oxuma müddətlərini hesabla")