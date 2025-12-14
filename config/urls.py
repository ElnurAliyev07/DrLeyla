from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.utils.translation import gettext_lazy as _
from apps.core.views import robots_txt
from django.contrib.sitemaps.views import sitemap
from apps.core.sitemap import (
    MultilangStaticSitemap,
    BlogPostSitemap,
    BlogCategorySitemap,
    BlogTagSitemap,
    ServiceSitemap,
    PortfolioSitemap,
    GallerySitemap,
)

sitemaps_dict = {
    "static": MultilangStaticSitemap,
    "blog": BlogPostSitemap,
    "categories": BlogCategorySitemap,
    "tags": BlogTagSitemap,
    "services": ServiceSitemap,
    "portfolio": PortfolioSitemap,
    "gallery": GallerySitemap,
}

urlpatterns = [
    path(f"{settings.ADMIN_URL}/", admin.site.urls),
    path("rosetta/", include("rosetta.urls")),
    path("i18n/", include("django.conf.urls.i18n")),
    path("robots.txt", robots_txt, name="robots_txt"),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps_dict}, name="sitemap"),
]

urlpatterns += i18n_patterns(
    path("", include("apps.core.urls")),
    path("services/", include("apps.services.urls")),
    path("portfolio/", include("apps.portfolio.urls")),
    path("gallery/", include("apps.gallery.urls")),
    path("blog/", include("apps.blog.urls")),
    path("contact/", include("apps.contact_form.urls")),
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)