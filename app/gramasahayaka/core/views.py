from django.contrib import messages
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render

from .forms import HelpRequestForm
from .models import HelpRequest

EMERGENCY_CONTACTS = [
    {'name': 'Ambulance', 'number': '108', 'icon': '🚑', 'color': 'rose'},
    {'name': 'Police', 'number': '100', 'icon': '🚓', 'color': 'blue'},
    {'name': 'Fire Service', 'number': '101', 'icon': '🔥', 'color': 'orange'},
    {'name': 'Women Helpline', 'number': '1091', 'icon': '🛡️', 'color': 'purple'},
    {'name': 'Child Helpline', 'number': '1098', 'icon': '👶', 'color': 'emerald'},
    {'name': 'Disaster Management', 'number': '1070', 'icon': '⚠️', 'color': 'amber'},
]


def home(request):
    stats = {
        'total': HelpRequest.objects.count(),
        'pending': HelpRequest.objects.filter(status='pending').count(),
        'resolved': HelpRequest.objects.filter(status='resolved').count(),
    }
    recent = HelpRequest.objects.all()[:5]
    return render(request, 'core/home.html', {'stats': stats, 'recent': recent})


def zoom(request):
    return render(request, 'core/zoom.html')


def help(request):
    if request.method == 'POST':
        form = HelpRequestForm(request.POST)
        if form.is_valid():
            help_request = form.save()
            request.session['last_tracking_id'] = help_request.tracking_id
            return redirect('thankyou')
        messages.error(request, 'Please correct the errors below.')
    else:
        initial = {}
        category = request.GET.get('category')
        if category in dict(HelpRequest.CATEGORY_CHOICES):
            initial['category'] = category
        form = HelpRequestForm(initial=initial)

    return render(request, 'core/help.html', {'form': form})


def thankyou(request):
    tracking_id = request.session.pop('last_tracking_id', None)
    return render(request, 'core/thankyou.html', {'tracking_id': tracking_id})


def submit_request(request):
    if request.method == 'POST':
        message = request.POST.get('message', '').strip()
        category = request.POST.get('category', 'Other')
        if category not in dict(HelpRequest.CATEGORY_CHOICES):
            category = 'Other'

        if message:
            help_request = HelpRequest.objects.create(
                name='Voice Request',
                category=category,
                location=request.POST.get('location', 'Not provided'),
                description=message,
                urgency='high',
            )
            request.session['last_tracking_id'] = help_request.tracking_id
            return redirect('thankyou')

        messages.error(request, 'Please speak or type a message before submitting.')
        return redirect('zoom')

    return redirect('zoom')


def track_request(request):
    tracking_id = request.GET.get('id', '').strip().upper()
    help_request = None

    if tracking_id:
        help_request = HelpRequest.objects.filter(tracking_id=tracking_id).first()
        if not help_request:
            messages.warning(request, f'No request found with ID: {tracking_id}')

    return render(request, 'core/track.html', {
        'help_request': help_request,
        'tracking_id': tracking_id,
    })


def dashboard(request):
    total = HelpRequest.objects.count()
    by_category = (
        HelpRequest.objects.values('category')
        .annotate(count=Count('id'))
        .order_by('-count')
    )
    by_status = (
        HelpRequest.objects.values('status')
        .annotate(count=Count('id'))
        .order_by('-count')
    )
    recent_requests = HelpRequest.objects.all()[:10]

    return render(request, 'core/dashboard.html', {
        'total': total,
        'pending': HelpRequest.objects.filter(status='pending').count(),
        'in_progress': HelpRequest.objects.filter(status='in_progress').count(),
        'resolved': HelpRequest.objects.filter(status='resolved').count(),
        'by_category': by_category,
        'by_status': by_status,
        'recent_requests': recent_requests,
    })


def emergency(request):
    return render(request, 'core/emergency.html', {'contacts': EMERGENCY_CONTACTS})
