from rest_framework import serializers

from apps.bookings.models import Booking


class DaySerializer(serializers.Serializer):
    date = serializers.DateField()


class TitleSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=60)


class BookingSerializer(serializers.ModelSerializer):
    room_name = serializers.CharField(source="room.name", read_only=True)
    booked_by = serializers.CharField(source="booked_by.first_name", read_only=True)

    class Meta:
        model = Booking
        fields = ["id", "room", "room_name", "booked_by", "title", "date", "start", "end"]
