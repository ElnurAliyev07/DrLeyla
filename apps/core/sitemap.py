from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from django.conf import settings
from django.utils.translation import activate, get_language, gettext as _
from apps.blog.models import BlogPost, BlogCategory, BlogTag
from apps.services.models import Service
from apps.portfolio.models import PortfolioItem
from apps.gallery.models import MediaAlbum
import logging

logger = logging.getLogger(__name__)

# Development üçün debug logları aktiv et
DEBUG = getattr(settings, 'DEBUG', False)

class MultilangStaticSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    static_mapping = {
        "home": "core:home",
        "about": "core:about",
        "contact": "core:contact",
        "blog": "blog:blog_list",
        "services": "services:list",
        "portfolio": "portfolio:list",
        "gallery": "gallery:gallery_list",
    }


    def items(self):
        # Static pages
        static_urls = list(self.static_mapping.keys())

        # Dynamic pages
        blog_urls = BlogPost.objects.filter(is_published=True)
        category_urls = BlogCategory.objects.filter(is_active=True)
        tag_urls = BlogTag.objects.filter(is_active=True)
        service_urls = Service.objects.filter(is_active=True)
        portfolio_urls = PortfolioItem.objects.filter(is_active=True)
        gallery_urls = MediaAlbum.objects.filter(is_active=True)

        if DEBUG:
            logger.debug(f"Static URLs: {len(static_urls)}")
            logger.debug(f"Blog Posts: {blog_urls.count()}")
            logger.debug(f"Blog Categories: {category_urls.count()}")
            logger.debug(f"Blog Tags: {tag_urls.count()}")
            logger.debug(f"Services: {service_urls.count()}")
            logger.debug(f"Portfolio Items: {portfolio_urls.count()}")
            logger.debug(f"Gallery Albums: {gallery_urls.count()}")

        # Combine all
        return static_urls + list(blog_urls) + list(category_urls) + list(tag_urls) + \
               list(service_urls) + list(portfolio_urls) + list(gallery_urls)

    def location(self, item):
        activate(get_language())

        # Static URLs
        if isinstance(item, str):
            url_name = self.static_mapping.get(item)
            if url_name:
                try:
                    url = reverse(url_name)
                    return url
                except Exception as e:
                    if DEBUG:
                        logger.error(f"Error resolving static URL {item}: {e}")
                    return f"/{get_language()}/{item}/"
            return f"/{get_language()}/{item}/"

        # Model instances
        try:
            return item.get_absolute_url()
        except Exception as e:
            if DEBUG:
                logger.error(f"Error resolving URL for {item}: {e}")
            return "/"

    def get_urls(self, site=None, **kwargs):
        current_lang = get_language()
        urls = []

        for lang, _ in settings.LANGUAGES:
            activate(lang)
            urls.extend(super().get_urls(site=site, **kwargs))
            if DEBUG:
                logger.debug(f"Generated {len(urls)} URLs for language {lang}")

        activate(current_lang)
        return urls

    def lastmod(self, item):
        if not isinstance(item, str):
            if hasattr(item, "updated_at"):
                return item.updated_at
            elif hasattr(item, "created_at"):
                return item.created_at
        return None


# Individual sitemaps for apps
class BlogPostSitemap(Sitemap):
    changefreq = "daily"
    priority = 0.9

    def items(self):
        return BlogPost.objects.filter(is_published=True)

    def location(self, obj):
        try:
            return obj.get_absolute_url()
        except Exception:
            return "/"

    def lastmod(self, obj):
        return getattr(obj, "updated_at", None)


class BlogCategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return BlogCategory.objects.filter(is_active=True)

    def location(self, obj):
        try:
            return obj.get_absolute_url()
        except Exception:
            return "/"

    def lastmod(self, obj):
        return getattr(obj, "created_at", None)


class BlogTagSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return BlogTag.objects.filter(is_active=True)

    def location(self, obj):
        try:
            return obj.get_absolute_url()
        except Exception:
            return "/"

    def lastmod(self, obj):
        return getattr(obj, "created_at", None)


class ServiceSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return Service.objects.filter(is_active=True)

    def location(self, obj):
        try:
            return obj.get_absolute_url()
        except Exception:
            return "/"

    def lastmod(self, obj):
        return getattr(obj, "updated_at", None)


class PortfolioSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return PortfolioItem.objects.filter(is_active=True)

    def location(self, obj):
        try:
            return obj.get_absolute_url()
        except Exception:
            return "/"

    def lastmod(self, obj):
        return getattr(obj, "updated_at", None)


class GallerySitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return MediaAlbum.objects.filter(is_active=True)

    def location(self, obj):
        try:
            return obj.get_absolute_url()
        except Exception:
            return "/"

    def lastmod(self, obj):
        return getattr(obj, "updated_at", None)
