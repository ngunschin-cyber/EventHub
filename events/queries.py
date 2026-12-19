from django.db.models import Q, F
from .models import Event


# Resolve N+1 query problem
def get_active_events():
    return Event.objects.filter(
        is_active=True
    ).select_related(
        'category',
        'organizer'
    ).prefetch_related(
        'attendees'
    )


# Advanced query using Q objects
def get_affordable_events():
    return Event.objects.filter(
        Q(price__lt=50.00) |
        Q(category__slug='web-dev')
    )


# Advanced query using F expressions
def get_over_capacity_events():
    return Event.objects.filter(
        registered_attendees__gt=F('max_capacity')
    )