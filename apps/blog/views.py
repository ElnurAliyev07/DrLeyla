from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.contrib import messages
from django.utils.translation import gettext as _
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import BlogPost, BlogCategory, BlogTag, BlogComment, BlogNewsletter
from apps.services.models import Service
from .forms import CommentForm, NewsletterForm

def blog_list(request):
    """Display all blog posts with filtering and search"""
    posts = BlogPost.objects.filter(is_published=True).select_related('category').prefetch_related('tags')
    
    # Category filter
    category_slug = request.GET.get('category')
    if category_slug:
        posts = posts.filter(category__slug=category_slug)
    
    # Tag filter
    tag_slug = request.GET.get('tag')
    if tag_slug:
        posts = posts.filter(tags__slug=tag_slug)
    
    # Search
    search_query = request.GET.get('search')
    if search_query:
        posts = posts.filter(
            Q(translations__title__icontains=search_query) |
            Q(translations__content__icontains=search_query) |
            Q(translations__excerpt__icontains=search_query)
        ).distinct()
    
    # Pagination
    paginator = Paginator(posts, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Sidebar data
    categories = BlogCategory.objects.filter(is_active=True).annotate(post_count=Count('posts'))
    popular_tags = BlogTag.objects.filter(is_active=True).annotate(post_count=Count('posts')).order_by('-post_count')[:10]
    featured_posts = BlogPost.objects.filter(is_published=True, is_featured=True)[:3]
    recent_posts = BlogPost.objects.filter(is_published=True)[:5]
    
    context = {
        'posts': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'popular_tags': popular_tags,
        'featured_posts': featured_posts,
        'recent_posts': recent_posts,
        'search_query': search_query,
        'current_category': category_slug,
        'current_tag': tag_slug,
        'newsletter_form': NewsletterForm(),
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/blog/blog_list.html', context)

def post_detail(request, slug):
    """Display individual blog post with comments"""
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    
    # Increment views
    post.increment_views()
    
    # Comments
    comments = BlogComment.objects.filter(post=post, is_approved=True).order_by('-created_at')
    comment_form = CommentForm()
    
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.ip_address = request.META.get('REMOTE_ADDR')
            comment.user_agent = request.META.get('HTTP_USER_AGENT', '')
            comment.save()
            messages.success(request, _('Your comment has been submitted and is awaiting approval.'))
            return redirect('blog:post_detail', slug=slug)
    
    # Related posts
    related_posts = post.get_related_posts()
    
    # Sidebar data
    categories = BlogCategory.objects.filter(is_active=True).annotate(post_count=Count('posts'))
    popular_tags = BlogTag.objects.filter(is_active=True).annotate(post_count=Count('posts')).order_by('-post_count')[:10]
    recent_posts = BlogPost.objects.filter(is_published=True).exclude(id=post.id)[:5]

    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'related_posts': related_posts,
        'categories': categories,
        'popular_tags': popular_tags,
        'recent_posts': recent_posts,
        'newsletter_form': NewsletterForm(),
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/blog/post_detail.html', context)

def category_posts(request, slug):
    """Display posts in a specific category"""
    category = get_object_or_404(BlogCategory, slug=slug, is_active=True)
    posts = BlogPost.objects.filter(category=category, is_published=True).select_related('category').prefetch_related('tags')
    
    # Pagination
    paginator = Paginator(posts, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Sidebar
    categories = BlogCategory.objects.filter(is_active=True).annotate(post_count=Count('posts'))
    featured_posts = BlogPost.objects.filter(is_published=True, is_featured=True)[:3]
    recent_posts = BlogPost.objects.filter(is_published=True)[:5]
    
    context = {
        'category': category,
        'posts': page_obj,
        'page_obj': page_obj,
        'categories': categories,
        'recent_posts': recent_posts,
        'newsletter_form': NewsletterForm(),
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/blog/category_posts.html', context)

@require_POST
def newsletter_subscribe(request):
    """Handle newsletter subscription"""
    form = NewsletterForm(request.POST)
    if form.is_valid():
        email = form.cleaned_data['email']
        name = form.cleaned_data.get('name', '')
        
        subscription, created = BlogNewsletter.objects.get_or_create(
            email=email,
            defaults={'name': name, 'is_active': True}
        )
        
        if created:
            return JsonResponse({'success': True, 'message': _('Successfully subscribed to newsletter!')})
        else:
            if subscription.is_active:
                return JsonResponse({'success': False, 'message': _('You are already subscribed!')})
            else:
                subscription.is_active = True
                subscription.save()
                return JsonResponse({'success': True, 'message': _('Welcome back! Subscription reactivated.')})
    
    return JsonResponse({'success': False, 'message': _('Please enter a valid email address.')})

def search_posts(request):
    """Search blog posts"""
    query = request.GET.get('q', '')
    posts = BlogPost.objects.filter(is_published=True).select_related('category').prefetch_related('tags')
    
    if query:
        posts = posts.filter(
            Q(translations__title__icontains=query) |
            Q(translations__content__icontains=query) |
            Q(translations__excerpt__icontains=query)
        ).distinct()
    
    # Pagination
    paginator = Paginator(posts, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Sidebar
    categories = BlogCategory.objects.filter(is_active=True).annotate(post_count=Count('posts'))
    recent_posts = BlogPost.objects.filter(is_published=True)[:5]
    
    context = {
        'posts': page_obj,
        'page_obj': page_obj,
        'query': query,
        'total_results': paginator.count,
        'newsletter_form': NewsletterForm(),
        'categories': categories,
        'recent_posts': recent_posts,
        'featured_services': Service.objects.filter(is_active=True, is_featured=True)[:6],
    }
    return render(request, 'pages/blog/search_results.html', context)
