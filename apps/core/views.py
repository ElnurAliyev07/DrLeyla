from django.shortcuts import render
from django.utils.translation import gettext as _
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.core.cache import cache
import json

from .models import SiteSettings, SocialLink
from apps.home.models import DoctorBioHome, Review, Section
from apps.about.models import DoctorBioAbout, Certificate, FAQ, AboutSection
from apps.services.models import Service
from apps.portfolio.models import PortfolioItem
from apps.blog.models import BlogPost

def home(request):
    """
    Homepage view: Displays doctor bio, services, portfolio, reviews, blog posts, and sections.
    Uses caching to improve performance for section data.
    """
    # Fetch cached sections or query if cache is empty
    sections = cache.get('home_sections')
    if not sections:
        sections = Section.objects.filter(is_active=True).prefetch_related('translations')
        cache.set('home_sections', sections, 60 * 5)  # Cache for 5 minutes

    # Create a dictionary for quick section lookup
    sections_dict = {s.page_type: s for s in sections}
    social_links = SocialLink.objects.filter(is_active=True).order_by('order')

    about_section_home = AboutSection.objects.first()
    if not about_section_home:
        about_section_home = AboutSection.objects.create()  # Default dəyərlərlə yaradılır
    # Fetch data for the homepage
    context = {
        'about_section_home': about_section_home,
        'doctor_bio_home': DoctorBioHome.objects.filter(is_active=True).prefetch_related('translations').first(),
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
        'featured_portfolio': PortfolioItem.objects.filter(is_active=True, is_featured=True)[:6],
        'latest_BlogPosts': BlogPost.objects.filter(is_published=True)[:3],
        'featured_reviews': Review.objects.filter(is_active=True, is_featured=True)[:3],
        # 'contact_info': ContactInfo.objects.first(),
        'service_section': sections_dict.get('service'),
        'results_section': sections_dict.get('results'),
        'about_section': sections_dict.get('about'),
        'reviews_section': sections_dict.get('reviews'),
        'blog_section': sections_dict.get('blog'),
        'appointment_section': sections_dict.get('appointment'),
        'social_links': social_links,

    }

    return render(request, 'pages/home.html', context)

def about(request):
    """
    About page view: Displays detailed doctor bio, certificates, reviews, FAQs, and services.
    """
    social_links = SocialLink.objects.filter(is_active=True).order_by('order')
    context = {
        'doctor_bio_about': DoctorBioAbout.objects.filter(is_active=True).prefetch_related('translations').first(),
        'certificates': Certificate.objects.filter(is_active=True),
        'featured_certificates': Certificate.objects.filter(is_active=True, is_featured=True)[:6],
        'reviews': Review.objects.filter(is_featured=True).order_by('-created_at')[:6],
        'faqs': FAQ.objects.filter(is_active=True).prefetch_related('translations')[:10],
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
        'social_links': social_links,
    }
    return render(request, 'pages/about.html', context)


def contact(request):
    """
    Contact page view: Displays contact information, doctor bio, FAQs, and services.
    """
    context = {
        # 'contact_info': ContactInfo.objects.first(),
        'doctor_bio_about': DoctorBioAbout.objects.filter(is_active=True).prefetch_related('translations').first(),
        'faqs': FAQ.objects.filter(is_active=True)[:5],
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/contact.html', context)

@require_http_methods(["POST"])
@csrf_exempt
def quick_contact(request):
    """
    Handle AJAX quick contact form submissions.
    Validates input and returns JSON response.
    """
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        phone = data.get('phone', '').strip()
        message = data.get('message', '').strip()
        
        if not name or not phone:
            return JsonResponse({
                'success': False,
                'message': _('Name and phone are required.')
            }, status=400)
        
        # Placeholder for saving to database or sending email
        # Example: ContactMessage.objects.create(name=name, phone=phone, message=message)
        
        return JsonResponse({
            'success': True,
            'message': _('Thank you! We will contact you soon.')
        }, status=200)
        
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'message': _('Invalid data format.')
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': _('An error occurred. Please try again.')
        }, status=500)

def robots_txt(request):
    """
    Serve robots.txt file for search engine crawlers.
    """
    content = (
        "User-agent: *\n"
        "Disallow: /admin/\n"
        "Sitemap: https://drleyla.mediamarketinq.az/sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain")