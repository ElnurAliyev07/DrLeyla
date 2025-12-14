from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from parler.admin import TranslatableAdmin
from ..models import PageSEO

@admin.register(PageSEO)
class PageSEOAdmin(TranslatableAdmin):
    list_display = ['page_type', 'seo_title', 'og_title', 'no_index', 'no_follow']
    list_editable = ['no_index', 'no_follow']
    fieldsets = (
        (_('Səhifə Məlumatları'), {
            'fields': ('page_type',),
            'description': mark_safe(
                _(
                    'Bu bölmədə səhifə tipini seçin:<br>'
                    '- <strong>Səhifə Tipi</strong>: Hansı səhifə üçün SEO parametrləri təyin olunur (məsələn, "Ana Səhifə", "Blog").'
                )
            )
        }),
        (_('Meta Məlumatları'), {
            'fields': ('seo_title', 'seo_description', 'meta_keywords', 'canonical_url'),
            'description': mark_safe(
                _(
                    'Bu bölmədə axtarış sistemləri üçün meta məlumatları daxil edin:<br>'
                    '- <strong>SEO Başlığı</strong>: Səhifənin axtarış sistemlərində görünəcək başlığı (məsələn, "Dr. Leyla - Rinoplastika").<br>'
                    '- <strong>SEO Təsviri</strong>: Səhifənin axtarış nəticələrindəki qısa təsviri.<br>'
                    '- <strong>Meta Açar Sözlər</strong>: Axtarış sistemləri üçün açar sözlər (məsələn, "rinoplastika, burun estetikası").<br>'
                    '- <strong>Kanonik URL</strong>: Səhifənin əsas URL-i (boş qala bilər).'
                )   
            )
        }),
        (_('Open Graph'), {
            'fields': ('og_title', 'og_description', 'og_image'),
            'description': mark_safe(
                _(
                    'Bu bölmədə sosial media paylaşımı üçün məlumatları daxil edin:<br>'
                    '- <strong>OG Başlığı</strong>: Sosial mediada paylaşılarkən görünəcək başlıq.<br>'
                    '- <strong>OG Təsviri</strong>: Sosial mediada paylaşılarkən görünəcək təsvir.<br>'
                    '- <strong>OG Şəkli</strong>: Sosial mediada paylaşılarkən görünəcək şəkil (şəkil faylı yükləyin).'
                )
            )
        }),
        (_('Brendinq'), {
            'fields': ('logo',),
            'description': mark_safe(
                _(
                    'Bu bölmədə səhifə üçün loqo əlavə edin:<br>'
                    '- <strong>Loqo</strong>: Səhifədə istifadə olunacaq loqo şəkli (şəkil faylı yükləyin).'
                )
            )
        }),
        (_('Robotlar'), {
            'fields': ('no_index', 'no_follow'),
            'description': mark_safe(
                _(
                    'Bu bölmədə axtarış sistemləri üçün robot qaydalarını təyin edin:<br>'
                    '- <strong>İndeks Etmə</strong>: Səhifənin axtarış sistemlərində indeks olunmasını istəmirsinizsə, bu seçimi aktiv edin.<br>'
                    '- <strong>İzləmə</strong>: Axtarış sistemlərinin səhifədəki linkləri izləməsini istəmirsinizsə, bu seçimi aktiv edin.'
                )
            )
        }),
    )