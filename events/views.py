from django.db.models import F, Q
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Category, Event
from .serializers import CategorySerializer, EventSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class EventViewSet(viewsets.ModelViewSet):
    # Resolve N+1 Query Bottleneck with select_related()
    queryset = Event.objects.select_related('category', 'organizer').filter(is_active=True)
    serializer_class = EventSerializer
    filterset_fields = ['category__slug', 'is_active']
    search_fields = ['title', 'description']
    ordering_fields = ['price', 'created_at']

    # Q Object Query: GET /api/events/affordable-or-webdev/
    @action(detail=False, methods=['get'], url_path='affordable-or-webdev')
    def affordable_or_webdev(self, request):
        events = Event.objects.select_related('category', 'organizer').filter(
            Q(price__lt=50.00) | Q(category__slug='web-dev')
        )
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)

    # F Expression Query: GET /api/events/overbooked/
    @action(detail=False, methods=['get'], url_path='overbooked')
    def overbooked(self, request):
        events = Event.objects.select_related('category', 'organizer').filter(
            registered_attendees__gt=F('max_capacity')
        )
        serializer = self.get_serializer(events, many=True)
        return Response(serializer.data)