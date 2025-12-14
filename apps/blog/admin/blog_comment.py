from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from ..models import BlogComment

@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ['name', 'post', 'is_approved', 'is_spam', 'created_at']
    list_filter = ['is_approved', 'is_spam', 'created_at']
    search_fields = ['name', 'email', 'content', 'post__translations__title']
    fieldsets = (
        (_('Şərh Məlumatları'), {
            'fields': ('post', 'name', 'email', 'website', 'content', 'is_approved', 'is_spam', 'ip_address', 'user_agent'),
            'description': mark_safe(
                'Bu bölmədə bloq şərhinin məlumatlarını idarə edin:<br>'
                '- <strong>Yazı</strong>: Şərhin aid olduğu bloq yazısını seçin.<br>'
                '- <strong>Ad</strong>: Şərhi yazan şəxsin adı (məsələn, "Aygün Məmmədova").<br>'
                '- <strong>E-poçt</strong>: Şərhi yazan şəxsin e-poçt ünvanı.<br>'
                '- <strong>Veb Sayt</strong>: Şərhi yazan şəxsin veb saytı (boş qala bilər).<br>'
                '- <strong>Məzmun</strong>: Şərhin tam mətni.<br>'
                '- <strong>Təsdiqlənib?</strong>: Şərhin saytda görünməsi üçün "Aktiv" seçin.<br>'
                '- <strong>Spamdır?</strong>: Şərhin spam olduğunu düşünürsünüzsə, bu seçimi aktiv edin.<br>'
                '- <strong>IP Ünvanı</strong>: Şərhi yazan şəxsin IP ünvanı (avtomatik doldurulur).<br>'
                '- <strong>İstifadəçi Agenti</strong>: Şərhi yazan şəxsin brauzer məlumatları (avtomatik doldurulur).'
            )
        }),
    )

    actions = ['approve_comments', 'mark_as_spam']

    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True, is_spam=False)
    approve_comments.short_description = _("Seçilmiş şərhləri təsdiqlə")

    def mark_as_spam(self, request, queryset):
        queryset.update(is_spam=True, is_approved=False)
    mark_as_spam.short_description = _("Seçilmiş şərhləri spam kimi işarələ")