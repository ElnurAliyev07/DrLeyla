from django.db import models
from django.utils.translation import gettext_lazy as _

class BlogComment(models.Model):
    post = models.ForeignKey('BlogPost', on_delete=models.CASCADE, related_name='comments', verbose_name=_('Yazı'))
    name = models.CharField(_('Ad'), max_length=100)
    email = models.EmailField(_('E-poçt'))
    website = models.URLField(_('Veb Sayt'), blank=True)
    content = models.TextField(_('Şərh'))
    
    is_approved = models.BooleanField(_('Təsdiqlənib'), default=False)
    is_spam = models.BooleanField(_('Spam'), default=False)
    
    ip_address = models.GenericIPAddressField(_('IP Ünvanı'), blank=True, null=True)
    user_agent = models.TextField(_('İstifadəçi Agenti'), blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Bloq Şərhi')
        verbose_name_plural = _('Bloq Şərhləri')
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.post.safe_translation_getter("title", default="Başlıqsız Yazı")}'