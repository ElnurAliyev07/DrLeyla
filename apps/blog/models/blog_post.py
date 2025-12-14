from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse
from django.utils import timezone
from parler.models import TranslatableModel, TranslatedFields
from django.utils.text import slugify
from PIL import Image
import os
from io import BytesIO
from django.core.files.base import File
from django.utils.translation import get_language
from django.core.exceptions import ValidationError

class BlogPost(TranslatableModel):
    STATUS_CHOICES = [
        ('draft', _('Qaralama')),
        ('published', _('Nəşr edilmiş')),
        ('archived', _('Arxivləşdirilmiş')),
    ]

    translations = TranslatedFields(
        title=models.CharField(_('Başlıq'), max_length=200),
        excerpt=models.TextField(_('Ön Baxış'), help_text=_('Ön baxış üçün qısa təsvir')),
        content=models.TextField(_('Məzmun')),
        meta_title=models.CharField(_('Meta Başlığı'), max_length=70, blank=True, help_text=_('Axtarış sistemləri üçün SEO başlığı (50-60 simvol tövsiyə olunur).')),
        meta_description=models.TextField(_('Meta Təsviri'), max_length=160, blank=True, help_text=_('Axtarış sistemləri üçün SEO təsviri (150-160 simvol tövsiyə olunur).')),
        meta_keywords=models.CharField(_('Meta Açar Sözlər'), max_length=255, blank=True, help_text=_('Vergüllə ayrılmış açar sözlər.')),
        og_title=models.CharField(_('OG Başlığı'), max_length=90, blank=True, help_text=_('Sosial media paylaşımı üçün başlıq.')),
        og_description=models.TextField(_('OG Təsviri'), max_length=200, blank=True, help_text=_('Sosial media paylaşımı üçün təsvir.')),
        twitter_title=models.CharField(_('Twitter Başlığı'), max_length=70, blank=True, help_text=_('Twitter kartları üçün başlıq.')),
        twitter_description=models.TextField(_('Twitter Təsviri'), max_length=200, blank=True, help_text=_('Twitter kartları üçün təsvir.')),
    )
    
    slug = models.SlugField(unique=True, blank=True, null=True)
    featured_image = models.ImageField(_('Əsas Şəkil'), upload_to='blog/posts/')
    thumbnail = models.ImageField(_('Kiçik Şəkil'), upload_to='blog/thumbnails/', blank=True, null=True)
    
    category = models.ForeignKey('BlogCategory', on_delete=models.CASCADE, related_name='posts', verbose_name=_('Kateqoriya'))
    tags = models.ManyToManyField('BlogTag', blank=True, related_name='posts', verbose_name=_('Etiketlər'))
    
    status = models.CharField(_('Status'), max_length=10, choices=STATUS_CHOICES, default='draft')
    is_published = models.BooleanField(_('Nəşr Edilib'), default=False)
    is_featured = models.BooleanField(_('Seçilmiş'), default=False)
    
    views_count = models.PositiveIntegerField(_('Baxışlar'), default=0)
    reading_time = models.PositiveIntegerField(_('Oxuma Müddəti (dəqiqə)'), default=5)
    
    og_image = models.ImageField(_('OG Şəkli'), upload_to='blog/og/', blank=True, null=True, help_text=_('Sosial media üçün şəkil (1200x630px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya əsas şəkil istifadə olunur.'))
    twitter_image = models.ImageField(_('Twitter Şəkli'), upload_to='blog/twitter/', blank=True, null=True, help_text=_('Twitter kartları üçün şəkil (1200x628px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya əsas şəkil istifadə olunur.'))
    no_index = models.BooleanField(_('İndeks Etmə'), default=False)
    no_follow = models.BooleanField(_('İzləmə'), default=False)
    logo = models.ImageField(_('Loqo'), upload_to='blog/logos/', blank=True, null=True, help_text=_('Xidmət üçün loqo şəkli (300x300px tövsiyə olunur). OG və Twitter şəkilləri üçün ehtiyat kimi istifadə olunur.'))
        
    published_at = models.DateTimeField(_('Nəşr Tarixi'), blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Bloq Yazısı')
        verbose_name_plural = _('Bloq Yazıları')
        ordering = ['-published_at', '-created_at']

    def __str__(self):
        return self.safe_translation_getter('title', default='Başlıqsız Yazı')

    def clean(self):
        super().clean()
        # Ensure English title is provided
        if not self.safe_translation_getter('title', language_code='en', any_language=False):
            raise ValidationError(_('İngilis dilində başlıq mütləq daxil edilməlidir.'))
        # Generate temporary slug to check for duplicates
        base_slug = slugify(self.safe_translation_getter('title', language_code='en', default='untitled'))
        if BlogPost.objects.filter(slug=base_slug).exclude(id=self.id).exists():
            counter = 1
            new_slug = f"{base_slug}-{counter}"
            while BlogPost.objects.filter(slug=new_slug).exclude(id=self.id).exists():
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
            while BlogPost.objects.filter(slug=self.slug).exclude(id=self.id).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1

        if self.is_published and not self.published_at:
            self.published_at = timezone.now()
        elif not self.is_published:
            self.published_at = None
            
        super().save(*args, **kwargs)
        
        if self.featured_image:
            self.create_thumbnail()

    def create_thumbnail(self):
        if not self.featured_image:
            return

        image = Image.open(self.featured_image.path)
        image.thumbnail((400, 300), Image.Resampling.LANCZOS)

        thumb_io = BytesIO()
        image.save(thumb_io, format='JPEG', quality=85)

        thumb_name = f"thumb_{os.path.basename(self.featured_image.name)}"
        self.thumbnail.save(thumb_name, File(thumb_io), save=False)
        super().save(update_fields=['thumbnail'])

    def get_absolute_url(self):
        lang = get_language()
        return f"/{lang}/blog/{self.slug}/"

    def get_related_posts(self, count=4):
        return BlogPost.objects.filter(
            category=self.category,
            is_published=True
        ).exclude(id=self.id)[:count]

    def increment_views(self):
        self.views_count += 1
        self.save(update_fields=['views_count'])

    def calculate_reading_time(self):
        total_words = sum(len(self.safe_translation_getter('content', language_code=lang).split())
                         for lang in ['en', 'az', 'ru'] if self.safe_translation_getter('content', language_code=lang))
        avg_words = total_words // 3
        reading_time = max(1, avg_words // 200)
        self.reading_time = reading_time
        self.save(update_fields=['reading_time'])
    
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