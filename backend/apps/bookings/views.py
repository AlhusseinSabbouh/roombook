from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.bookings import services
from apps.bookings.models import Booking
from apps.bookings.serializers import BookingSerializer, DaySerializer, TitleSerializer


class BookingListView(APIView):
    """GET: the bookings of one day, /api/bookings/?date=2027-01-04. POST: book a room."""

    def get(self, request):
        day = DaySerializer(data=request.query_params)
        day.is_valid(raise_exception=True)
        bookings = services.bookings_of(day.validated_data["date"])
        return Response(BookingSerializer(bookings, many=True).data)

    def post(self, request):
        serializer = BookingSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        booking = services.book_room(request.user, **serializer.validated_data)
        return Response(BookingSerializer(booking).data, status=201)


class MyBookingsView(APIView):
    def get(self, request):
        return Response(BookingSerializer(services.bookings_by(request.user), many=True).data)


class RenameView(APIView):
    def post(self, request, booking_id):
        booking = get_object_or_404(Booking, id=booking_id, booked_by=request.user)
        serializer = TitleSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        booking = services.rename_booking(booking, serializer.validated_data["title"])
        return Response(BookingSerializer(booking).data)
