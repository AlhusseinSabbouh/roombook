from rest_framework import serializers

from apps.rooms.models import Room


class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ["id", "name", "seats", "has_screen", "color", "repair_note"]


class RepairSerializer(serializers.Serializer):
    note = serializers.CharField(max_length=100)
