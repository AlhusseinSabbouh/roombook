"""The rules for bookings. Views call these functions and contain no rules themselves."""

from datetime import datetime

from apps.bookings.models import Booking
from apps.rooms.services import CLOSES, OPENS
from config.errors import RuleBroken


def bookings_of(day):
    return Booking.objects.filter(date=day).select_related("room", "booked_by")


def bookings_by(user):
    return Booking.objects.filter(booked_by=user).select_related("room", "booked_by")


def has_started(booking):
    return datetime.combine(booking.date, booking.start) < datetime.now()


def book_room(user, room, title, date, start, end):
    if room.repair_note:
        raise RuleBroken(f"{room.name} is under repair: {room.repair_note}.")
    if end <= start:
        raise RuleBroken("A meeting has to end after it starts.")
    if start < OPENS or end > CLOSES:
        raise RuleBroken(f"The building is open from {OPENS:%H:%M} to {CLOSES:%H:%M}.")
    if datetime.combine(date, start) < datetime.now():
        raise RuleBroken("A meeting cannot start in the past.")
    return Booking.objects.create(
        room=room, booked_by=user, title=title, date=date, start=start, end=end
    )


def rename_booking(booking, title):
    if has_started(booking):
        raise RuleBroken("This meeting has already started.")
    booking.title = title
    booking.save()
    return booking
