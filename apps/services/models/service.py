from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from parler.models import TranslatableModel, TranslatedFields

class Service(TranslatableModel):
    translations = TranslatedFields(
        title=models.CharField(_('Xidmət Başlığı'), max_length=200),
        category_name=models.CharField(_('Kateqoriya Adı'), max_length=100, blank=True),
        description=models.TextField(_('Təsvir')),
        short_description=models.CharField(_('Qısa Təsvir'), max_length=300, blank=True),
        procedure_details=models.TextField(_('Prosedur Detalları'), blank=True),
        preparation_instructions=models.TextField(_('Hazırlıq Təlimatları'), blank=True),
        recovery_information=models.TextField(_('Bərpa Məlumatları'), blank=True),
        benefits=models.TextField(_('Faydalar'), blank=True),
        risks_considerations=models.TextField(_('Risklər və Mülahizələr'), blank=True),
        slug=models.SlugField(_('Slug'), max_length=200, blank=True),
        about_heading=models.CharField(_('Haqqında Başlıq'), max_length=200, blank=True, default='Bu Xidmət Haqqında'),
        procedure_details_heading=models.CharField(_('Prosedur Detalları Başlığı'), max_length=200, blank=True, default='Prosedur Detalları'),
        benefits_heading=models.CharField(_('Faydalar Başlığı'), max_length=200, blank=True, default='Faydalar'),
        preparation_instructions_heading=models.CharField(_('Hazırlıq Təlimatları Başlığı'), max_length=200, blank=True, default='Hazırlıq Təlimatları'),
        recovery_information_heading=models.CharField(_('Bərpa Məlumatları Başlığı'), max_length=200, blank=True, default='Bərpa və Sonrakı Qulluq'),
        risks_considerations_heading=models.CharField(_('Risklər və Mülahizələr Başlığı'), max_length=200, blank=True, default='Risklər və Mülahizələr'),
        video_heading=models.CharField(_('Video Başlığı'), max_length=200, blank=True, default='Video Məlumat'),
        gallery_heading=models.CharField(_('Galereya Başlığı'), max_length=200, blank=True, default='Galereya'),
        meta_title=models.CharField(_('Meta Başlığı'), max_length=70, blank=True, help_text=_('Axtarış sistemləri üçün SEO başlığı (50-60 simvol tövsiyə olunur).')),
        meta_description=models.TextField(_('Meta Təsviri'), max_length=160, blank=True, help_text=_('Axtarış sistemləri üçün SEO təsviri (150-160 simvol tövsiyə olunur).')),
        meta_keywords=models.CharField(_('Meta Açar Sözlər'), max_length=255, blank=True, help_text=_('Vergüllə ayrılmış açar sözlər.')),
        og_title=models.CharField(_('OG Başlığı'), max_length=90, blank=True, help_text=_('Sosial media paylaşımı üçün başlıq.')),
        og_description=models.TextField(_('OG Təsviri'), max_length=200, blank=True, help_text=_('Sosial media paylaşımı üçün təsvir.')),
        twitter_title=models.CharField(_('Twitter Başlığı'), max_length=70, blank=True, help_text=_('Twitter kartları üçün başlıq.')),
        twitter_description=models.TextField(_('Twitter Təsviri'), max_length=200, blank=True, help_text=_('Twitter kartları üçün təsvir.')),
    )
    featured_image = models.ImageField(_('Əsas Şəkil'), upload_to='services/', blank=True, null=True)
    video_url = models.URLField(_('Video URL'), blank=True)
    video_file = models.FileField(_('Video Faylı'), upload_to='services/videos/', blank=True, null=True)
    price_range = models.CharField(_('Qiymət Aralığı'), max_length=100, blank=True)
    duration = models.CharField(_('Müddət'), max_length=100, blank=True)
    is_featured = models.BooleanField(_('Seçilmişdir'), default=False)
    is_active = models.BooleanField(_('Aktivdir'), default=True)
    requires_consultation = models.BooleanField(_('Məsləhətləşmə Tələb Olunur'), default=True)
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)
    og_image = models.ImageField(_('OG Şəkli'), upload_to='services/og/', blank=True, null=True, help_text=_('Sosial media üçün şəkil (1200x630px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya əsas şəkil istifadə olunur.'))
    twitter_image = models.ImageField(_('Twitter Şəkli'), upload_to='services/twitter/', blank=True, null=True, help_text=_('Twitter kartları üçün şəkil (1200x628px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya əsas şəkil istifadə olunur.'))
    no_index = models.BooleanField(_('İndeks Etmə'), default=False)
    no_follow = models.BooleanField(_('İzləmə'), default=False)
    logo = models.ImageField(_('Loqo'), upload_to='services/logos/', blank=True, null=True, help_text=_('Xidmət üçün loqo şəkli (300x300px tövsiyə olunur). OG və Twitter şəkilləri üçün ehtiyat kimi istifadə olunur.'))

    class Meta:
        verbose_name = _('Xidmət')
        verbose_name_plural = _('Xidmətlər')
        ordering = ['-is_featured', 'translations__category_name', 'id']

    def __str__(self):
        return self.safe_translation_getter('title', default='Başlıqsız Xidmət')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.safe_translation_getter('title', default='untitled'))
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('services:detail', kwargs={'slug': self.slug})

    def get_canonical_url(self):
        return self.get_absolute_url()

    def get_og_image(self):
        if self.og_image:
            return self.og_image.url
        if self.logo:
            return self.logo.url
        if self.featured_image:
            return self.featured_image.url
        return ''

    def get_twitter_image(self):
        if self.twitter_image:
            return self.twitter_image.url
        if self.logo:
            return self.logo.url
        if self.featured_image:
            return self.featured_image.url
        return ''