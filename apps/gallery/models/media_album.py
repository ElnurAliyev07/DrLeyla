from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from parler.models import TranslatableModel, TranslatedFields
from django.utils.text import slugify
from django.core.exceptions import ValidationError

class MediaAlbum(TranslatableModel):
    translations = TranslatedFields(
        title=models.CharField(_('Başlıq'), max_length=200),
        description=models.TextField(_('Təsvir'), blank=True),
        meta_title=models.CharField(_('Meta Başlığı'), max_length=70, blank=True, help_text=_('Axtarış sistemləri üçün SEO başlığı (50-60 simvol tövsiyə olunur).')),
        meta_description=models.TextField(_('Meta Təsviri'), max_length=160, blank=True, help_text=_('Axtarış sistemləri üçün SEO təsviri (150-160 simvol tövsiyə olunur).')),
        meta_keywords=models.CharField(_('Meta Açar Sözlər'), max_length=255, blank=True, help_text=_('Vergüllə ayrılmış açar sözlər.')),
        og_title=models.CharField(_('OG Başlığı'), max_length=90, blank=True, help_text=_('Sosial media paylaşımı üçün başlıq.')),
        og_description=models.TextField(_('OG Təsviri'), max_length=200, blank=True, help_text=_('Sosial media paylaşımı üçün təsvir.')),
        twitter_title=models.CharField(_('Twitter Başlığı'), max_length=70, blank=True, help_text=_('Twitter kartları üçün başlıq.')),
        twitter_description=models.TextField(_('Twitter Təsviri'), max_length=200, blank=True, help_text=_('Twitter kartları üçün təsvir.')),
    )
    slug = models.SlugField(unique=True, blank=True, null=True)
    category = models.ForeignKey('MediaCategory', on_delete=models.CASCADE, related_name='albums', verbose_name=_('Kateqoriya'))
    cover_image = models.ImageField(_('Örtük Şəkli'), upload_to='media/albums/covers/')
    date_created = models.DateField(_('Yaradılma Tarixi'))
    is_featured = models.BooleanField(_('Seçilmiş'), default=False)
    is_active = models.BooleanField(_('Aktiv'), default=True)
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    og_image = models.ImageField(_('OG Şəkli'), upload_to='gallery/og/', blank=True, null=True, help_text=_('Sosial media üçün şəkil (1200x630px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya örtük şəkli istifadə olunur.'))
    twitter_image = models.ImageField(_('Twitter Şəkli'), upload_to='gallery/twitter/', blank=True, null=True, help_text=_('Twitter kartları üçün şəkil (1200x628px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya örtük şəkli istifadə olunur.'))
    no_index = models.BooleanField(_('İndeks Etmə'), default=False)
    no_follow = models.BooleanField(_('İzləmə'), default=False)
    logo = models.ImageField(_('Loqo'), upload_to='gallery/logos/', blank=True, null=True, help_text=_('Xidmət üçün loqo şəkli (300x300px tövsiyə olunur). OG və Twitter şəkilləri üçün ehtiyat kimi istifadə olunur.'))

    class Meta:
        verbose_name = _('Media Albomu')
        verbose_name_plural = _('Media Albomları')
        ordering = ['-is_featured', 'order', '-date_created']

    def __str__(self):
        return self.safe_translation_getter('title', default='Başlıqsız Albom')

    def clean(self):
        super().clean()
        # Ensure English title is provided
        if not self.safe_translation_getter('title', language_code='en', any_language=False):
            raise ValidationError(_('İngilis dilində başlıq mütləq daxil edilməlidir.'))
        # Generate temporary slug to check for duplicates
        base_slug = slugify(self.safe_translation_getter('title', language_code='en', default='untitled'))
        if not self.slug and MediaAlbum.objects.filter(slug=base_slug).exclude(id=self.id).exists():
            counter = 1
            new_slug = f"{base_slug}-{counter}"
            while MediaAlbum.objects.filter(slug=new_slug).exclude(id=self.id).exists():
                counter += 1
                new_slug = f"{base_slug}-{counter}"
            self.slug = new_slug

    def save(self, *args, **kwargs):
        # Generate slug from English title
        base_title = self.safe_translation_getter('title', language_code='en', default='untitled')
        base_slug = slugify(base_title)
        if not self.slug or self.slug != base_slug:
            self.slug = base_slug
            counter = 1
            while MediaAlbum.objects.filter(slug=self.slug).exclude(id=self.id).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('gallery:album_detail', kwargs={'slug': self.slug})

    def get_media_count(self):
        return self.media_items.filter(is_active=True).count()

    def get_canonical_url(self):
        return self.get_absolute_url()

    def get_og_image(self):
        if self.og_image:
            return self.og_image.url
        if self.logo:
            return self.logo.url
        return ''

    def get_twitter_image(self):
        if self.twitter_image:
            return self.twitter_image.url
        if self.logo:
            return self.logo.url
        return ''