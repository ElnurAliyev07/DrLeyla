from django.db import models
from django.utils.translation import gettext_lazy as _
from parler.models import TranslatableModel, TranslatedFields
from PIL import Image
import os
from io import BytesIO
from django.core.files.base import File

class MediaItem(TranslatableModel):
    MEDIA_TYPES = [
        ('image', _('Şəkil')),
        ('video', _('Video')),
    ]

    translations = TranslatedFields(
        title=models.CharField(_('Başlıq'), max_length=200, blank=True),
        description=models.TextField(_('Təsvir'), blank=True),
    )
    album = models.ForeignKey('MediaAlbum', on_delete=models.CASCADE, related_name='media_items', verbose_name=_('Albom'))
    media_type = models.CharField(_('Media Tipi'), max_length=10, choices=MEDIA_TYPES)
    image = models.ImageField(_('Şəkil'), upload_to='media/images/', blank=True, null=True)
    thumbnail = models.ImageField(_('Kiçik Şəkil'), upload_to='media/thumbnails/', blank=True, null=True)
    video_file = models.FileField(_('Video Faylı'), upload_to='media/videos/', blank=True, null=True)
    video_url = models.URLField(_('Video URL'), blank=True, help_text=_('YouTube və ya Vimeo URL'))
    video_thumbnail = models.ImageField(_('Video Kiçik Şəkli'), upload_to='media/video_thumbnails/', blank=True, null=True)
    tags = models.CharField(_('Etiketlər'), max_length=500, blank=True, help_text=_('Vergüllə ayrılmış etiketlər'))
    date_taken = models.DateField(_('Çəkiliş Tarixi'), blank=True, null=True)
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktiv'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('Media Elementi')
        verbose_name_plural = _('Media Elementləri')
        ordering = ['order', '-date_taken', '-created_at']

    def __str__(self):
        title = self.safe_translation_getter('title', default=None)
        return title or f'{self.media_type} - {self.album.safe_translation_getter("title", default="Başlıqsız Albom")}'

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.image and self.media_type == 'image':
            self.create_thumbnail()

    def create_thumbnail(self):
        if not self.image:
            return

        image = Image.open(self.image.path)
        image.thumbnail((300, 300), Image.Resampling.LANCZOS)

        thumb_io = BytesIO()
        image.save(thumb_io, format='JPEG', quality=85)

        thumb_name = f"thumb_{os.path.basename(self.image.name)}"
        self.thumbnail.save(thumb_name, File(thumb_io), save=False)
        super().save(update_fields=['thumbnail'])

    def get_display_image(self):
        if self.media_type == 'image':
            return self.thumbnail or self.image
        elif self.media_type == 'video':
            return self.video_thumbnail
        return None

    def get_video_embed_url(self):
        if not self.video_url:
            return None

        if 'youtube.com' in self.video_url or 'youtu.be' in self.video_url:
            if 'youtu.be' in self.video_url:
                video_id = self.video_url.split('/')[-1]
            else:
                video_id = self.video_url.split('v=')[1].split('&')[0]
            return f'https://www.youtube.com/embed/{video_id}'
        elif 'vimeo.com' in self.video_url:
            video_id = self.video_url.split('/')[-1]
            return f'https://player.vimeo.com/video/{video_id}'
        
        return self.video_url