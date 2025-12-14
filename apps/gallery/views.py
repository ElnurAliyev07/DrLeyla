from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from .models import MediaCategory, MediaAlbum, MediaItem
from apps.services.models import Service

def gallery_list(request):
    """Display all media categories and featured/recent albums."""
    categories = MediaCategory.objects.filter(is_active=True).prefetch_related('translations')
    featured_albums = MediaAlbum.objects.filter(is_active=True, is_featured=True).select_related('category').prefetch_related('translations')[:6]
    recent_albums = MediaAlbum.objects.filter(is_active=True).select_related('category').prefetch_related('translations').order_by('-date_created')[:8]

    context = {
        'categories': categories,
        'featured_albums': featured_albums,
        'recent_albums': recent_albums,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/gallery/gallery_list.html', context)

def category_albums(request, slug):
    """Display albums in a specific category with pagination."""
    category = get_object_or_404(MediaCategory, slug=slug, is_active=True)
    albums = MediaAlbum.objects.filter(category=category, is_active=True).select_related('category').prefetch_related('translations')

    # Pagination
    paginator = Paginator(albums, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'category': category,
        'page_obj': page_obj,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'gallery/category_albums.html', context)

def album_detail(request, slug):
    """Display media items in an album with filtering, search, and pagination."""
    album = get_object_or_404(MediaAlbum, slug=slug, is_active=True)
    media_items = MediaItem.objects.filter(album=album, is_active=True).select_related('album').prefetch_related('translations')

    # Filter by media type
    media_type = request.GET.get('type', '').strip()
    if media_type in ['image', 'video']:
        media_items = media_items.filter(media_type=media_type)
    elif media_type:
        media_items = media_items.none()

    # Search functionality
    search_query = request.GET.get('search', '').strip()
    if search_query:
        media_items = media_items.filter(
            Q(translations__title__icontains=search_query) |
            Q(translations__description__icontains=search_query) |
            Q(tags__icontains=search_query)
        ).distinct()

    # Pagination
    paginator = Paginator(media_items, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Related albums
    related_albums = MediaAlbum.objects.filter(
        category=album.category, is_active=True
    ).exclude(id=album.id).select_related('category').prefetch_related('translations')[:4]

    context = {
        'album': album,
        'media_items': page_obj,
        'page_obj': page_obj,
        'related_albums': related_albums,
        'current_filter': media_type if media_type in ['image', 'video'] else None,
        'search_query': search_query,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/gallery/album_detail.html', context)

def media_search(request):
    """Search across all media items with pagination."""
    query = request.GET.get('q', '').strip()
    media_items = MediaItem.objects.filter(
        is_active=True, album__is_active=True
    ).select_related('album').prefetch_related('translations', 'album__translations')

    if query:
        media_items = media_items.filter(
            Q(translations__title__icontains=query) |
            Q(translations__description__icontains=query) |
            Q(tags__icontains=query) |
            Q(album__translations__title__icontains=query)
        ).distinct()

    # Pagination
    paginator = Paginator(media_items, 24)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'media_items': page_obj,
        'page_obj': page_obj,
        'query': query,
        'total_results': paginator.count,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'gallery/search_results.html', context)