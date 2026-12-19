from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category, Event
from .serializers import (
    CategorySerializer,
    EventSerializer
)

from .queries import (
    get_active_events,
    get_affordable_events,
    get_over_capacity_events
)


class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class EventViewSet(viewsets.ModelViewSet):

    queryset = Event.objects.all().select_related(
        'category',
        'organizer'
    ).prefetch_related(
        'attendees'
    )

    serializer_class = EventSerializer

    filterset_fields = [
        'category',
        'category__slug',
        'organizer',
        'is_active',
        'price'
    ]

    search_fields = [
        'title',
        'description'
    ]

    ordering_fields = [
        'price',
        'event_date',
        'created_at'
    ]

    @action(detail=False, methods=['get'])
    def active(self, request):
        events = get_active_events()
        serializer = self.get_serializer(
            events, many=True
        )
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def affordable(self, request):
        events = get_affordable_events()
        serializer = self.get_serializer(
            events, many=True
        )
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def over_capacity(self, request):
        events = get_over_capacity_events()
        serializer = self.get_serializer(
            events, many=True
        )
        return Response(serializer.data)