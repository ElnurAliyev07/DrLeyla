from django.db import models
from parler.models import TranslatableModel, TranslatedFields
from django.utils.translation import gettext_lazy as _
from django.core.cache import cache

class PageType(models.TextChoices):
    HOME = 'home', _('Ana Səhifə')
    BLOG = 'blog', _('Blog (Siyahı Səhifəsi)')
    PORTFOLIO = 'portfolio', _('Portfolio (Siyahı Səhifəsi)')
    SERVICES = 'services', _('Xidmətlər (Siyahı Səhifəsi)')
    CONTACT = 'contact', _('Əlaqə')
    ABOUT = 'about', _('Haqqımızda')
    GALLERY = 'gallery', _('Qalereya (Siyahı Səhifəsi)')

class PageSEO(TranslatableModel):
    page_type = models.CharField(
        max_length=50,
        choices=PageType.choices,
        unique=True,
    )

    translations = TranslatedFields(
        seo_title=models.CharField(_('SEO Başlığı'), max_length=255, blank=True, null=True),
        seo_description=models.TextField(_('SEO Təsviri'), blank=True, null=True),
        meta_keywords=models.CharField(_('Meta Açar Sözlər'), max_length=255, blank=True, null=True),
        og_title=models.CharField(_('OG Başlığı'), max_length=255, blank=True, null=True),
        og_description=models.TextField(_('OG Təsviri'), blank=True, null=True),
    )

    og_image = models.ImageField(upload_to="seo/og-images/", blank=True, null=True, verbose_name=_('OG Şəkli'))
    logo = models.ImageField(upload_to="seo/logos/", blank=True, null=True, verbose_name=_('Loqo'))
    canonical_url = models.URLField(_('Kanonik URL'), blank=True, null=True)
    no_index = models.BooleanField(_('İndeks Etmə'), default=False)
    no_follow = models.BooleanField(_('İzləmə'), default=False)

    class Meta:
        verbose_name = _('Səhifə SEO')
        verbose_name_plural = _('Səhifələr üçün SEO')

    def __str__(self):
        return f"{self.get_page_type_display()}"

    @staticmethod
    def get_seo(page_type, language=None):
        cache_key = f"seo_{page_type}_{language or 'default'}"
        seo = cache.get(cache_key)

        if not seo:
            try:
                if language:
                    seo = PageSEO.objects.language(language).get(page_type=page_type)
                else:
                    seo = PageSEO.objects.get(page_type=page_type)
            except PageSEO.DoesNotExist:
                seo = None

            cache.set(cache_key, seo, 60 * 60)

        return seo