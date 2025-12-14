from django.db import models
from parler.models import TranslatableModel, TranslatedFields
from django.utils.translation import gettext_lazy as _

class DoctorBioAbout(TranslatableModel):
    translations = TranslatedFields(
        full_name=models.CharField(_('Tam Ad'), max_length=100),
        professional_title=models.CharField(_('Peşəkar Başlıq'), max_length=200),
        short_bio=models.TextField(_('Qısa Bioqrafiya'), help_text=_('Haqqında səhifəsi üçün qısa təsvir')),
        full_bio=models.TextField(_('Tam Bioqrafiya'), help_text=_('Haqqında səhifəsi üçün ətraflı bioqrafiya')),
        education=models.TextField(_('Təhsil'), blank=True),
        professional_experience=models.TextField(_('Peşəkar Təcrübə'), blank=True),
        specializations=models.TextField(_('İxtisaslar'), blank=True),
        achievements=models.TextField(_('Nailiyyətlər və Mükafatlar'), blank=True),
        education_label=models.CharField(_('Təhsil Etiketi'), max_length=100, default='Təhsil'),
        professional_experience_label=models.CharField(_('Peşəkar Təcrübə Etiketi'), max_length=100, default='Peşə Təcrübəsi'),
        specializations_label=models.CharField(_('İxtisaslar Etiketi'), max_length=100, default='İxtisaslar'),
        achievements_label=models.CharField(_('Nailiyyətlər Etiketi'), max_length=100, default='Nailiyyətlər və Mükafatlar'),
        cv_label=models.CharField(_('CV Etiketi'), max_length=100, default='CV'),
    )
    profile_photo = models.ImageField(_('Profil Şəkli'), upload_to='doctor/', blank=True, null=True)
    cv_file = models.FileField(_('CV Faylı'), upload_to='doctor/documents/', blank=True, null=True)
    email = models.EmailField(_('E-poçt'), blank=True)
    is_active = models.BooleanField(_('Aktivdir?'), default=True)
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)

    class Meta:
        verbose_name = _('Doktor Bioqrafiyası (Haqqında)')
        verbose_name_plural = _('Həkim məlumatları')

    def __str__(self):
        return self.safe_translation_getter('full_name', default="Doktor Bioqrafiyası (Haqqında)")
    

class Certificate(TranslatableModel):
    translations = TranslatedFields(
        title=models.CharField(_('Sertifikat Başlığı'), max_length=200),
        institution=models.CharField(_('Təşkilat'), max_length=200),
        description=models.TextField(_('Təsvir'), blank=True),
    )
    certificate_image = models.ImageField(_('Sertifikat Şəkli'), upload_to='certificates/')
    date_obtained = models.DateField(_('Əldə Edilmə Tarixi'), blank=True, null=True)
    is_featured = models.BooleanField(_('Seçilmişdir?'), default=False)
    order = models.PositiveIntegerField(_('Sıralama'), default=0)
    is_active = models.BooleanField(_('Aktivdir?'), default=True)

    class Meta:
        verbose_name = _('Sertifikat')
        verbose_name_plural = _('Həkim Sertifikatları')
        ordering = ['order', '-date_obtained']

    def __str__(self):
        return self.title
    

class FAQ(TranslatableModel):
    translations = TranslatedFields(
        title=models.CharField(_('Bölmə Başlığı'), max_length=100, default='Tez-tez Verilən Suallar'),
        description=models.TextField(_('Bölmə Təsviri'), default='Xidmətlərimiz və prosedurlarımızla bağlı ümumi suallar'),
        question=models.CharField(_('Sual'), max_length=200),
        answer=models.TextField(_('Cavab')),
    )
    is_active = models.BooleanField(_('Aktivdir?'), default=True)
    created_at = models.DateTimeField(_('Yaradılma Tarixi'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Yenilənmə Tarixi'), auto_now=True)

    class Meta:
        verbose_name = _('Tez-tez Verilən Suallar')
        verbose_name_plural = _('Tez-tez Verilən Suallar')

    def __str__(self):
        return self.safe_translation_getter('question', default="Tez-tez Verilən Sual")
    

class AboutSection(TranslatableModel):
    # Telefon nömrəsi translatable deyil
    phone_number = models.CharField(max_length=20, default='+208-6666-0112', verbose_name='Telefon nömrəsi')

    # Tərcümə oluna bilən sahələr
    translations = TranslatedFields(
        time_for_meet_title=models.CharField(max_length=100, default='Görüş vaxtı', verbose_name='Görüş vaxtı başlığı'),
        monday_friday_label=models.CharField(max_length=100, default='Bazar ertəsi - Cümə', verbose_name='Bazar ertəsi - Cümə etiketi'),
        monday_friday_time=models.CharField(max_length=100, default='Səhər 9:00 - Axşam 6:00', verbose_name='Bazar ertəsi - Cümə vaxtı'),
        saturday_sunday_label=models.CharField(max_length=100, default='Şənbə - Bazar', verbose_name='Şənbə - Bazar etiketi'),
        saturday_sunday_time=models.CharField(max_length=100, default='Səhər 9:00 - Axşam 6:00', verbose_name='Şənbə - Bazar vaxtı'),
        emergency_care_title=models.CharField(max_length=100, default='Təcili yardım üçün', verbose_name='Təcili yardım başlığı'),
        about_me_label=models.CharField(max_length=100, default='Haqqımda', verbose_name='Haqqımda etiketi'),
        journey_title=models.CharField(max_length=200, default='Tibb sahəsində səyahətim', verbose_name='Səyahət başlığı'),
        description1=models.TextField(
            default='Mən Dr. Tushar Raja, [İxtisas, məsələn, Daxili Xəstəliklər Mütəxəssisi], hərtərəfli, sübuta əsaslanan tibbi xidmət göstərməyə həvəsli bir həkiməm. 12 ildən çox təcrübə ilə minlərlə xəstəni empatiya, dəqiqlik və sədaqətlə müalicə etmək şərəfinə nail olmuşam.',
            verbose_name='Təsvir 1'
        ),
        description2=models.TextField(
            default='Mən qətiyyətlə inanıram ki, tibb yalnız xəstəlikləri müalicə etməkdən ibarət deyil, insanlara başa düşmək, etibar qazanmaq və onları uzunmüddətli sağlamlığa yönəltməkdən ibarətdir.',
            verbose_name='Təsvir 2'
        ),
        send_message_button=models.CharField(max_length=100, default='MESAJ GÖNDƏR', verbose_name='Mesaj göndər düyməsi')
    )

    class Meta:
        verbose_name = 'Haqqında bölməsi'
        verbose_name_plural = 'Haqqında bölmələri'

    def __str__(self):
        return 'Haqqında bölməsi'