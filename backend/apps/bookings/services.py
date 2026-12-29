"""The rules for bookings. Views call these functions and contain no rules themselves."""

from apps.bookings.models import Booking


def bookings_of(day):
    return Booking.objects.filter(date=day).select_related("room", "booked_by")
