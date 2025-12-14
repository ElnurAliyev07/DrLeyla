from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.safestring import mark_safe
from ..models import BlogNewsletter

@admin.register(BlogNewsletter)
class BlogNewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'name', 'is_active', 'subscribed_at']
    list_filter = ['is_active', 'subscribed_at']
    search_fields = ['email', 'name']
    fieldsets = (
        (_('Abunə Məlumatları'), {
            'fields': ('email', 'name', 'is_active', 'subscribed_at', 'unsubscribed_at'),
            'description': mark_safe(
                'Bu bölmədə xəbər bülleteninə abunə məlumatlarını idarə edin:<br>'
                '- <strong>E-poçt</strong>: Abunəçinin e-poçt ünvanı (unikal olmalıdır).<br>'
                '- <strong>Ad</strong>: Abunəçinin adı (boş qala bilər).<br>'
                '- <strong>Aktivdir?</strong>: Abunəliyin aktiv olması üçün "Aktiv" seçin.<br>'
                '- <strong>Abunə Tarixi</strong>: Abunəliyin başladığı tarix (avtomatik doldurulur).<br>'
                '- <strong>Abunəlikdən Çıxma Tarixi</strong>: Abunəliyin ləğv edildiyi tarix (boş qala bilər).'
            )
        }),
    )

    actions = ['activate_subscriptions', 'deactivate_subscriptions']

    def activate_subscriptions(self, request, queryset):
        queryset.update(is_active=True)
    activate_subscriptions.short_description = _("Seçilmiş abunəlikləri aktiv et")

    def deactivate_subscriptions(self, request, queryset):
        queryset.update(is_active=False)
    deactivate_subscriptions.short_description = _("Seçilmiş abunəlikləri deaktiv et")