from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.utils.translation import gettext as _
from django.contrib import messages
from django.core.paginator import Paginator
import json
from django.utils.text import slugify  # 🔥 slugify import
from .models import Service, ServiceInquiry, ServiceFAQ

def service_list(request):
    search_query = request.GET.get('search', '').strip()
    
    services = Service.objects.filter(is_active=True)
    
    # Search functionality
    if search_query:
        services = services.filter(
            translations__title__icontains=search_query
        ) | services.filter(
            translations__description__icontains=search_query
        )
    
    # Pagination
    paginator = Paginator(services, 12)  # Show 12 services per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'services': page_obj,
        'search_query': search_query,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/services/list.html', context)


def service_detail(request, slug):
    """Service detail page"""
    service = get_object_or_404(
        Service.objects.active_translations(),
        translations__slug=slug,
        is_active=True
    )
    
    service_faqs = service.faqs.filter(is_active=True)
    general_faqs = ServiceFAQ.objects.filter(is_active=True)[:5]
    
    context = {
        'service': service,
        'service_faqs': service_faqs,
        'general_faqs': general_faqs,
        'gallery_images': service.images.filter(is_active=True),
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/services/detail.html', context)

@require_http_methods(["POST"])
@csrf_exempt
def service_inquiry(request):
    """Handle service inquiry form submissions"""
    try:
        data = json.loads(request.body)
        
        # Required fields validation
        required_fields = ['service_id', 'full_name', 'email', 'phone']
        for field in required_fields:
            if not data.get(field, '').strip():
                return JsonResponse({
                    'success': False,
                    'message': _('Please fill in all required fields.')
                })
        
        # Get service
        try:
            service = Service.objects.get(id=data['service_id'], is_active=True)
        except Service.DoesNotExist:
            return JsonResponse({
                'success': False,
                'message': _('Invalid service selected.')
            })
        
        # Create inquiry
        inquiry = ServiceInquiry.objects.create(
            service=service,
            full_name=data['full_name'].strip(),
            email=data['email'].strip(),
            phone=data['phone'].strip(),
            age=data.get('age') or None,
            preferred_date=data.get('preferred_date') or None,
            preferred_time=data.get('preferred_time', '').strip(),
            message=data.get('message', '').strip(),
            medical_conditions=data.get('medical_conditions', '').strip(),
            medications=data.get('medications', '').strip(),
            allergies=data.get('allergies', '').strip(),
            privacy_consent=data.get('privacy_consent', False),
            marketing_consent=data.get('marketing_consent', False),
        )
        
        return JsonResponse({
            'success': True,
            'message': _('Thank you for your inquiry! We will contact you within 24 hours.')
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': _('An error occurred. Please try again or contact us directly.')
        })


def services_api(request):
    """API endpoint for getting services data (for AJAX calls)"""
    category_id = request.GET.get('category')
    
    services = Service.objects.filter(is_active=True)
    if category_id:
        services = services.filter(category_id=category_id)
    
    services_data = []
    for service in services:
        services_data.append({
            'id': service.id,
            'title': service.title,
            'short_description': service.short_description,
            'price_range': service.price_range,
            'duration': service.duration,
            'url': service.get_absolute_url(),
            'featured_image': service.featured_image.url if service.featured_image else None,
        })
    
    return JsonResponse({
        'services': services_data
    })
