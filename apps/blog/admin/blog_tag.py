from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import BlogTag
from django.utils.text import slugify

@admin.register(BlogTag)
class BlogTagAdmin(TranslatableAdmin):
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['translations__name', 'slug']

    fieldsets = (
        (_('Əsas Məlumatlar'), {
            'fields': ('name', 'slug'),
            'description': mark_safe(
                'Bu bölmədə bloq etiketinin əsas məlumatlarını daxil edin:<br>'
                '- <strong>Ad</strong>: Etiketin adı (məsələn, "Estetik Cərrahiyyə").<br>'
                '- <strong>Slug</strong>: URL-də istifadə olunacaq qısa ad (avtomatik doldurulur, lakin dəyişdirilə bilər).'
            )
        }),
        (_('Status'), {
            'fields': ('is_active',),
            'description': mark_safe(
                'Bu bölmədə etiketin statusunu idarə edin:<br>'
                '- <strong>Aktivdir?</strong>: Etiketin saytda görünməsi üçün "Aktiv" seçin.'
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