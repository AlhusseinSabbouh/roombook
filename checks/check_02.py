from datetime import timedelta

from django.contrib.auth.models import User
from rest_framework.test import APIClient

from apps.bookings.models import Booking
from tools import TOMORROW, book, booked, expect, person, room


def works():
    """A room can be booked, and the answer is the new booking"""
    focus_room = room()
    answer = booked(person(), focus_room)
    assert Booking.objects.count() == 1, "the booking is not in the database"
    assert answer.get("title") == "Meeting" and answer.get("id"), "the answer is not the booking"


def who():
    """The person who is signed in owns the booking, whatever else is sent"""
    person("lina")
    other = User.objects.get(username="lina").id
    answer = book(person("sara"), room(), booked_by=other)
    if answer.status_code != 400:
        expect(answer, 201, "a booking")
        owner = Booking.objects.get().booked_by.username
        assert owner == "sara", f"Sara was signed in, but the booking belongs to {owner}"
    expect(APIClient().post("/api/bookings/"), 401, "a booking without signing in")


def on_the_board():
    """The new booking is on the board of that day"""
    api, focus_room = person(), room()
    booked(api, focus_room)
    day = api.get("/api/bookings/", {"date": TOMORROW})
    assert [b["title"] for b in day.data] == ["Meeting"], "the board does not show it"


def opening_hours():
    """Before 08:00 and after 18:00 nobody can book, but the whole day is fine"""
    api, focus_room = person(), room()
    expect(book(api, focus_room, "07:59", "09:00"), 409, "07:59 to 09:00")
    expect(book(api, focus_room, "17:00", "18:01"), 409, "17:00 to 18:01")
    expect(book(api, focus_room, "08:00", "18:00"), 201, "08:00 to 18:00")


def order():
    """A meeting ends after it starts"""
    api, focus_room = person(), room()
    expect(book(api, focus_room, "11:00", "10:00"), 409, "11:00 to 10:00")
    expect(book(api, focus_room, "10:00", "10:00"), 409, "10:00 to 10:00")


def past():
    """A meeting cannot start in the past"""
    yesterday = TOMORROW - timedelta(days=2)
    expect(book(person(), room(), day=yesterday), 409, "a meeting yesterday")


def repair():
    """A room under repair cannot be booked, and the answer says why"""
    answer = expect(book(person(), room(repair_note="Broken lamp")), 409, "a room under repair")
    assert answer.data.get("detail"), "the answer has no reason in the field detail"


def fields():
    """A missing title or a time that is no time is refused with 400"""
    api, focus_room = person(), room()
    expect(book(api, focus_room, title=""), 400, "an empty title")
    expect(book(api, focus_room, start="soon"), 400, 'the start "soon"')
    assert Booking.objects.count() == 0, "a wrong booking is in the database"


CHECKS = [works, who, on_the_board, opening_hours, order, past, repair, fields]
