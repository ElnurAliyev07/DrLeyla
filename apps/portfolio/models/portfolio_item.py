from django.db import models
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator
from parler.models import TranslatableModel, TranslatedFields
from taggit.managers import TaggableManager
from django.core.exceptions import ValidationError
import re

class PortfolioItem(TranslatableModel):
    translations = TranslatedFields(
        title=models.CharField(_('Başlıq'), max_length=200),
        description=models.TextField(_('Təsvir'), blank=True),
        procedure_details=models.TextField(_('Prosedur Detalları'), blank=True,
                                         help_text=_('Prosedurun icra detalları')),
        patient_story=models.TextField(_('Pasyent Hekayəsi'), blank=True,
                                     help_text=_('Anonim pasyent rəyi və ya hekayəsi')),
        meta_title=models.CharField(_('Meta Başlığı'), max_length=70, blank=True, help_text=_('Axtarış sistemləri üçün SEO başlığı (50-60 simvol tövsiyə olunur).')),
        meta_description=models.TextField(_('Meta Təsviri'), max_length=160, blank=True, help_text=_('Axtarış sistemləri üçün SEO təsviri (150-160 simvol tövsiyə olunur).')),
        meta_keywords=models.CharField(_('Meta Açar Sözlər'), max_length=255, blank=True, help_text=_('Vergüllə ayrılmış açar sözlər.')),
        og_title=models.CharField(_('OG Başlığı'), max_length=90, blank=True, help_text=_('Sosial media paylaşımı üçün başlıq.')),
        og_description=models.TextField(_('OG Təsviri'), max_length=200, blank=True, help_text=_('Sosial media paylaşımı üçün təsvir.')),
        twitter_title=models.CharField(_('Twitter Başlığı'), max_length=70, blank=True, help_text=_('Twitter kartları üçün başlıq.')),
        twitter_description=models.TextField(_('Twitter Təsviri'), max_length=200, blank=True, help_text=_('Twitter kartları üçün təsvir.')),
    )
    slug = models.SlugField(_('Slug'), max_length=200, unique=True, blank=True)
    category = models.ForeignKey('PortfolioCategory', on_delete=models.CASCADE, 
                               related_name='items', verbose_name=_('Kateqoriya'))
    
    before_image = models.ImageField(_('Əvvəl Şəkli'), upload_to='portfolio/before/')
    after_image = models.ImageField(_('Sonra Şəkli'), upload_to='portfolio/after/')
    
    video_url = models.URLField(_('Video URL'), blank=True, 
                               help_text=_('Prosedur üçün YouTube və ya Vimeo URL'))
    video_file = models.FileField(_('Video Faylı'), upload_to='portfolio/videos/', 
                                 blank=True, null=True)
    video_thumbnail = models.ImageField(_('Video Kiçik Şəkli'), upload_to='portfolio/thumbnails/', 
                                       blank=True, null=True)
    
    procedure_date = models.DateField(_('Prosedur Tarixi'), blank=True, null=True)
    duration = models.CharField(_('Prosedur Müddəti'), max_length=100, blank=True,
                              help_text=_('məsələn, "2 saat", "45 dəqiqə"'))
    recovery_time = models.CharField(_('Bərpa Müddəti'), max_length=100, blank=True,
                                   help_text=_('məsələn, "1-2 həftə", "3 gün"'))
    
    patient_age_range = models.CharField(_('Pasyentin Yaş Aralığı'), max_length=20, blank=True,
                                       help_text=_('məsələn, "25-30", "40-45"'))
    patient_gender = models.CharField(_('Pasyentin Cinsi'), max_length=10, 
                                    choices=[('M', _('Kişi')), ('F', _('Qadın')), ('O', _('Digər'))],
                                    blank=True)
    
    satisfaction_rating = models.PositiveIntegerField(_('Pasyent Məmnuniyyəti'), 
                                                    validators=[MinValueValidator(1), MaxValueValidator(5)],
                                                    blank=True, null=True,
                                                    help_text=_('1-5 ulduz'))
    healing_quality = models.CharField(_('Bərpa Keyfiyyəti'), max_length=20,
                                     choices=[
                                         ('excellent', _('Əla')),
                                         ('good', _('Yaxşı')),
                                         ('fair', _('Orta')),
                                     ], blank=True)
    
    tags = TaggableManager(_('Etiketlər'), help_text=_('Filtirləmə üçün etiketlər (məsələn, burun, rinoplastika, estetik)'))
    
    is_featured = models.BooleanField(_('Seçilmişdir'), default=False,
                                    help_text=_('Əsas səhifədə və seçilmiş bölmələrdə göstər'))
    is_active = models.BooleanField(_('Aktivdir'), default=True)
    show_patient_info = models.BooleanField(_('Pasyent Məlumatlarını Göstər'), default=True,
                                          help_text=_('Anonim pasyent məlumatlarını göstər'))
    
    patient_consent = models.BooleanField(_('Pasyent Razılığı'), default=False,
                                        help_text=_('Pasyent şəkillərin istifadəsinə razılıq verib'))
    consent_date = models.DateField(_('Razılıq Tarixi'), blank=True, null=True)
    
    og_image = models.ImageField(_('OG Şəkli'), upload_to='portfolio/og/', blank=True, null=True, help_text=_('Sosial media üçün şəkil (1200x630px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya əsas şəkil istifadə olunur.'))
    twitter_image = models.ImageField(_('Twitter Şəkli'), upload_to='portfolio/twitter/', blank=True, null=True, help_text=_('Twitter kartları üçün şəkil (1200x628px tövsiyə olunur). Əgər qoyulmayıbsa, loqo və ya əsas şəkil istifadə olunur.'))
    no_index = models.BooleanField(_('İndeks Etmə'), default=False)
    no_follow = models.BooleanField(_('İzləmə'), default=False)
    logo = models.ImageField(_('Loqo'), upload_to='portfolio/logos/', blank=True, null=True, help_text=_('Xidmət üçün loqo şəkli (300x300px tövsiyə olunur). OG və Twitter şəkilləri üçün ehtiyat kimi istifadə olunur.'))

    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)

    class Meta:
        verbose_name = _('Portfel Elementi')
        verbose_name_plural = _('Portfel Elementləri')
        ordering = ['-is_featured', '-procedure_date', '-created_at']

    def __str__(self):
        return self.safe_translation_getter('title', default='Başlıqsız Element')

    def clean(self):
        if self.video_url:
            if not re.match(r'^(https?://)?(www\.)?(youtube\.com|vimeo\.com)/.+$', self.video_url):
                raise ValidationError(_('Video URL keçərli YouTube və ya Vimeo URL olmalıdır.'))
        super().clean()

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.safe_translation_getter('title', default='untitled'))
            base_slug = self.slug
            counter = 1
            while PortfolioItem.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('portfolio:detail', kwargs={'slug': self.slug})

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

    def get_related_items(self, limit=3):
        return PortfolioItem.objects.filter(
            category=self.category,
            is_active=True,
            patient_consent=True
        ).exclude(id=self.id).select_related('category').prefetch_related('images')[:limit]