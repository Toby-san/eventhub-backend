from rest_framework import serializers
from .models import Category, Event

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class EventSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    organizer_email = serializers.EmailField(source='organizer.email', read_only=True)

    class Meta:
        model = Event
        fields = [
            'id', 'title', 'description',
            'category', 'category_name',
            'organizer', 'organizer_email',
            'price', 'max_capacity', 'registered_attendees',
            'is_active', 'created_at',
        ]