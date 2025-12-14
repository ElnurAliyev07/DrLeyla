from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
from django.utils.translation import gettext as _
from taggit.models import Tag
from apps.services.models import Service
from .models import PortfolioItem, PortfolioCategory


def portfolio_list(request):
    """Portfolio listing with filtering capabilities"""
    category_slug = request.GET.get('category')
    filter_slug = request.GET.get('filter')
    search_query = request.GET.get('search', '').strip()
    sort_by = request.GET.get('sort', 'featured')  # featured, date, rating
    
    # Base queryset - only show items with patient consent
    items = PortfolioItem.objects.filter(is_active=True, patient_consent=True).select_related('category').prefetch_related('images', 'tags')
    
    # Get filter options
    categories = PortfolioCategory.objects.filter(is_active=True)
    tags = Tag.objects.all()
    
    # Apply category filter
    selected_category = None
    if category_slug:
        selected_category = get_object_or_404(PortfolioCategory, slug=category_slug, is_active=True)
        items = items.filter(category=selected_category)
    
    # Apply search
    if search_query:
        items = items.filter(
            Q(translations__title__icontains=search_query) |
            Q(translations__description__icontains=search_query) |
            Q(tags__name__icontains=search_query)
        )
    
    # Apply sorting
    if sort_by == 'date':
        items = items.order_by('-procedure_date', '-created_at')
    elif sort_by == 'rating':
        items = items.order_by('-satisfaction_rating', '-created_at')
    else:  # featured
        items = items.order_by('-is_featured', '-created_at')
    
    # Pagination
    paginator = Paginator(items, 12)  # Show 12 items per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Only show featured items if no category or filter is selected
    featured_items = []
    if not (category_slug or filter_slug):
        featured_items = PortfolioItem.objects.filter(
            is_active=True, 
            patient_consent=True, 
            is_featured=True
        ).select_related('category').prefetch_related('images', 'tags')[:6]
    
    context = {
        'items': page_obj,
        'categories': categories,
        'tags': tags,
        'selected_category': selected_category,
        'search_query': search_query,
        'sort_by': sort_by,
        'featured_items': featured_items,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/portfolio/list.html', context)


def portfolio_detail(request, slug):
    """Portfolio item detail page"""
    item = get_object_or_404(PortfolioItem, slug=slug, is_active=True, patient_consent=True)
    related_items = item.get_related_items()
    reviews = item.reviews.filter(is_active=True)
    additional_images = item.images.filter(is_active=True)
    
    # Safely handle images
    all_images = []
    if item.before_image:
        all_images.append(item.before_image)
    if item.after_image:
        all_images.append(item.after_image)
    all_images.extend(additional_images)
    
    context = {
        'item': item,
        'related_items': related_items,
        'reviews': reviews,
        'additional_images': additional_images,
        'all_images': all_images,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/portfolio/detail.html', context)


def portfolio_api(request):
    """API endpoint for AJAX filtering"""
    category_id = request.GET.get('category')
    tags = request.GET.get('tags', '').split(',') if request.GET.get('tags') else []
    min_rating = request.GET.get('min_rating')
    page = int(request.GET.get('page', 1))
    per_page = int(request.GET.get('per_page', 20))
    
    items = PortfolioItem.objects.filter(is_active=True, patient_consent=True).select_related('category').prefetch_related('images', 'tags')
    
    if category_id:
        items = items.filter(category_id=category_id)
    
    if tags:
        items = items.filter(tags__name__in=[tag.strip() for tag in tags if tag.strip()])
    
    if min_rating:
        try:
            min_rating = int(min_rating)
            items = items.filter(satisfaction_rating__gte=min_rating)
        except ValueError:
            pass  # Ignore invalid min_rating
    
    # Pagination
    paginator = Paginator(items, per_page)
    page_obj = paginator.get_page(page)
    
    items_data = []
    for item in page_obj:
        items_data.append({
            'id': item.id,
            'title': item.title,
            'description': item.description[:100] + '...' if len(item.description) > 100 else item.description,
            'category': item.category.name,
            'before_image': item.before_image.url if item.before_image else '',
            'after_image': item.after_image.url if item.after_image else '',
            'url': item.get_absolute_url(),
            'satisfaction_rating': item.satisfaction_rating,
            'procedure_date': item.procedure_date.isoformat() if item.procedure_date else None,
            'tags': list(item.tags.names()),
        })
    
    return JsonResponse({
        'items': items_data,
        'total_count': paginator.count,
        'page': page,
        'total_pages': paginator.num_pages,
    })