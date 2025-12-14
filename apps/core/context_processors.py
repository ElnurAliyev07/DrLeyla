from django.core.cache import cache
from django.urls import resolve, Resolver404
from django.utils.translation import get_language
from .models import PageSEO, SiteSettings

def site_context(request):
    settings = cache.get('site_settings')
    if not settings:
        settings = SiteSettings.objects.first()
        cache.set('site_settings', settings, 60*60)

    language_code = get_language()
    page_type = 'custom'

    # Default SEO
    seo_data = {
        'seo_title': settings.safe_translation_getter('site_title', language_code=language_code, default='My Website') if settings else 'My Website',
        'seo_description': settings.safe_translation_getter('meta_description', language_code=language_code, default='Welcome to our website') if settings else 'Welcome to our website',
        'meta_keywords': settings.safe_translation_getter('meta_keywords', language_code=language_code, default='') if settings else '',
        'og_title': settings.safe_translation_getter('site_title', language_code=language_code, default='My Website') if settings else 'My Website',
        'og_description': settings.safe_translation_getter('meta_description', language_code=language_code, default='Welcome to our website') if settings else 'Welcome to our website',
        'og_image': None,
        'logo': settings.default_logo.url if settings and settings.default_logo else None,
        'canonical_url': request.build_absolute_uri(),
        'no_index': False,
        'no_follow': False,
    }

    try:
        match = resolve(request.path_info)
        view_name = match.view_name or ''
        app, _, name = view_name.rpartition(':')

        # Ümumi səhifələr
        if name in ['home', 'index', 'about', 'contact']:
            page_type = name

        # List səhifələr
        elif app == 'blog' and name == 'blog_list':
            page_type = 'blog'
            seo_data.update({
                'seo_title': f"Blog | {seo_data['seo_title']}",
                'seo_description': f"Explore our latest blog posts | {seo_data['seo_description']}",
                'og_title': 'Blog',
                'og_description': 'Explore our latest blog posts',
            })

        elif app == 'services' and name == 'list':
            page_type = 'services'
            seo = PageSEO.get_seo(page_type='services', language=language_code)
            default_title = f"Services | {seo_data['seo_title']}"
            default_description = f"Explore our professional services | {seo_data['seo_description']}"
            seo_data.update({
                'seo_title': seo.seo_title if seo and seo.seo_title else default_title,
                'seo_description': seo.seo_description if seo and seo.seo_description else default_description,
                'og_title': seo.og_title if seo and seo.og_title else 'Services',
                'og_description': seo.og_description if seo and seo.og_description else default_description,
                'og_image': seo.og_image.url if seo and seo.og_image else None,
                'logo': (seo.logo.url if seo and seo.logo else (settings.default_logo.url if settings and settings.default_logo else None)),
                'canonical_url': seo.canonical_url if seo and seo.canonical_url else request.build_absolute_uri(),
                'no_index': seo.no_index if seo else False,
                'no_follow': seo.no_follow if seo else False,
            })

        elif app == 'portfolio' and name == 'list':
            page_type = 'portfolio'
            seo_data.update({
                'seo_title': f"Portfolio | {seo_data['seo_title']}",
                'seo_description': f"Discover our portfolio | {seo_data['seo_description']}",
                'og_title': 'Portfolio',
                'og_description': 'Discover our portfolio',
            })

        elif app == 'gallery' and name == 'gallery_list':
            page_type = 'gallery'
            seo_data.update({
                'seo_title': f"Gallery | {seo_data['seo_title']}",
                'seo_description': f"Explore our media gallery | {seo_data['seo_description']}",
                'og_title': 'Gallery',
                'og_description': 'Explore our media gallery',
            })

        # Əlavə SEO varsa PageSEO modelindən
        seo = PageSEO.get_seo(page_type=page_type, language=language_code)
        if seo:
            seo_data.update({
                'seo_title': seo.seo_title or seo_data['seo_title'],
                'seo_description': seo.seo_description or seo_data['seo_description'],
                'meta_keywords': seo.meta_keywords or seo_data['meta_keywords'],
                'og_title': seo.og_title or seo_data['og_title'],
                'og_description': seo.og_description or seo_data['og_description'],
                'og_image': seo.og_image.url if seo.og_image else seo_data['og_image'],
                'logo': (seo.logo.url if seo.logo else (settings.default_logo.url if settings and settings.default_logo else None)),
                'canonical_url': seo.canonical_url or seo_data['canonical_url'],
                'no_index': seo.no_index,
                'no_follow': seo.no_follow,
            })

    except Resolver404:
        pass

    # Absolute og_image URL yarat
    if seo_data['og_image']:
        # əgər admin paneldən şəkil seçilibsə
        seo_data['og_image'] = request.build_absolute_uri(seo_data['og_image'])

    return {
        'site_settings': settings,
        'seo_data': seo_data,
        'page_type': page_type,
    }
