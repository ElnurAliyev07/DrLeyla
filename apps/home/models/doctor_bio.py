from django.db import models
from parler.models import TranslatableModel, TranslatedFields
from django.utils.translation import gettext_lazy as _

class DoctorBioHome(TranslatableModel):
    translations = TranslatedFields(
        title=models.CharField(_('Başlıq'), max_length=200, default='Meet Dr. Leyla Jafarova — Your Trusted Healthcare Partner'),
        short_bio=models.TextField(_('Qısa Bioqrafiya'), help_text=_('Ana səhifə üçün qısa təsvir'), default='Burun estetikası və funksional burun cərrahiyyəsi sahəsində 10+ il təcrübə. Hər xəstə üçün fərdi yanaşma və təbii nəticələr.'),
        successful_operations_label=models.CharField(_('Uğurlu Əməliyyat Etiketi'), max_length=100, default='Uğurlu Əməliyyat'),
        years_experience_label=models.CharField(_('Təcrübə İlləri Etiketi'), max_length=100, default='İl Təcrübə'),
        satisfaction_rate_label=models.CharField(_('Məmnuniyyət Etiketi'), max_length=100, default='Məmnuniyyət'),
    )
    hero_photo = models.ImageField(_('Hero Şəkli'), upload_to='doctor/', blank=True, null=True)
    intro_video_url = models.URLField(_('İntro Video URL'), blank=True, help_text=_('YouTube və ya Vimeo URL'))
    intro_video_file = models.FileField(_('İntro Video Faylı'), upload_to='doctor/videos/', blank=True, null=True)
    successful_operations = models.PositiveIntegerField(_('Uğurlu Əməliyyatlar'), default=500)
    years_experience = models.PositiveIntegerField(_('Təcrübə İlləri'), default=10)
    satisfaction_rate = models.PositiveIntegerField(_('Məmnuniyyət Dərəcəsi (%)'), default=98)
    is_active = models.BooleanField(_('Aktivdir?'), default=True)
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)

    class Meta:
        verbose_name = _('Ana səhifə üçün Həkim məlumatları')
        verbose_name_plural = _('Ana səhifə üçün Həkim məlumatları')

    def __str__(self):
        return self.safe_translation_getter('title', default="Doktor Bioqrafiyası (Ana Səhifə)")
