from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.translation import gettext as _
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm, QuickContactForm
from .models import ContactSubmission
import json


def contact_form_view(request):
    """Main contact form page"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.ip_address = request.META.get('REMOTE_ADDR')
            submission.user_agent = request.META.get('HTTP_USER_AGENT', '')
            submission.save()
            
            # Send notification email
            try:
                send_contact_notification(submission)
            except Exception as e:
                pass  # Log error in production
            
            messages.success(request, _('Thank you for your message! We will contact you soon.'))
            return redirect('contact_form:success')
    else:
        form = ContactForm()
    
    return render(request, 'pages/contact_form/contact_form.html', {'form': form})


def contact_success(request):
    """Contact form success page"""
    return render(request, 'pages/contact_form/success.html')


@require_POST
@csrf_exempt
def quick_contact_ajax(request):
    """Handle quick contact form via AJAX"""
    try:
        data = json.loads(request.body)
        form = QuickContactForm(data)
        
        if form.is_valid():
            # Create contact submission
            submission = ContactSubmission.objects.create(
                full_name=form.cleaned_data['name'],
                phone=form.cleaned_data['phone'],
                email='',  # Not required for quick contact
                inquiry_type='appointment',
                subject=_('Quick Contact Request'),
                message=form.cleaned_data.get('message', ''),
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                privacy_consent=True  # Assumed for quick contact
            )
            
            # Send notification
            try:
                send_contact_notification(submission)
            except Exception as e:
                pass
            
            return JsonResponse({
                'success': True,
                'message': _('Thank you! We will contact you within 24 hours.')
            })
        else:
            return JsonResponse({
                'success': False,
                'message': _('Please check your information and try again.')
            })
            
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': _('An error occurred. Please try again.')
        })


def send_contact_notification(submission):
    """Send email notification for new contact submission"""
    subject = f"New Contact Form Submission - {submission.subject}"
    message = f"""
    New contact form submission received:
    
    Name: {submission.full_name}
    Email: {submission.email}
    Phone: {submission.phone}
    Type: {submission.get_inquiry_type_display()}
    Subject: {submission.subject}
    
    Message:
    {submission.message}
    
    Preferred Date: {submission.preferred_date or 'Not specified'}
    Preferred Time: {submission.preferred_time or 'Not specified'}
    
    Submitted: {submission.created_at}
    """
    
    send_mail(
        subject,
        message,
        settings.EMAIL_HOST_USER,
        ['info@drleylajafarov.az'],  # Replace with actual email
        fail_silently=False,
    )
