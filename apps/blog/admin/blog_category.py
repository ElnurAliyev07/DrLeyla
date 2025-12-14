from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import BlogCategory
from django.utils.text import slugify

@admin.register(BlogCategory)
class BlogCategoryAdmin(TranslatableAdmin):
    list_display = ['name', 'slug', 'post_count', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['translations__name', 'translations__description', 'slug']

    def post_count(self, obj):
        return obj.get_post_count()
    post_count.short_description = _('Yazılar')

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('name', 'description', 'slug'),
            'description': mark_safe(
                'Bu bölmədə bloq kateqoriyasının əsas məlumatlarını daxil edin:<br>'
                '- <strong>Ad</strong>: Kateqoriyanın adı (məsələn, "Rinoplastika").<br>'
                '- <strong>Təsvir</strong>: Kateqoriya haqqında qısa məlumat (boş qala bilər).<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).'
            )
        }),
        (_('Görünüş Parametrləri'), {
            'fields': ('color', 'icon'),
            'description': mark_safe(
                'Bu bölmədə kateqoriyanın vizual parametrlərini təyin edin:<br>'
                '- <strong>Rəng</strong>: Kateqoriya üçün rəng kodu (məsələn, "#007bff" mavi rəng üçün).<br>'
                '- <strong>İkon</strong>: Kateqoriya üçün ikon sinfi (məsələn, "fas fa-folder").'
            )
        }),
        (_('Status'), {
            'fields': ('is_active',),
            'description': mark_safe(
                'Bu bölmədə kateqoriyanın statusunu idarə edin:<br>'
                '- <strong>Aktivdir?</strong>: Kateqoriyanın saytda görünməsi üçün "Aktiv" seçin.'
            )
        }),
    )

    def get_prepopulated_fields(self, request, obj=None):
        return {}

    def save_model(self, request, obj, form, change):
        if not obj.slug:
            name = obj.safe_translation_getter('name', default='unnamed')
            obj.slug = slugify(name)
        super().save_model(request, obj, form, change)