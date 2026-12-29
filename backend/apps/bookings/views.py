from rest_framework.response import Response
from rest_framework.views import APIView

from apps.bookings import services
from apps.bookings.serializers import BookingSerializer, DaySerializer


class BookingListView(APIView):
    """The bookings of one day: /api/bookings/?date=2027-01-04"""

    def get(self, request):
        day = DaySerializer(data=request.query_params)
        day.is_valid(raise_exception=True)
        bookings = services.bookings_of(day.validated_data["date"])
        return Response(BookingSerializer(bookings, many=True).data)
