from datetime import timedelta

from apps.bookings.models import Booking
from tools import TOMORROW, booked, expect, person, room


def cancel(api, booking):
    return api.post(f"/api/bookings/{booking['id']}/cancel/")


def mine():
    """I can cancel my own booking"""
    sara = person()
    answer = expect(cancel(sara, booked(sara, room())), 200, "cancel")
    assert answer.data.get("cancelled") is True, "the answer has no field cancelled: true"


def not_mine():
    """Somebody else's booking: 404, and it stays"""
    booking = booked(person("sara"), room())
    expect(cancel(person("omar"), booking), 404, "Omar cancels Sara's booking")
    answer = person("sara").get("/api/bookings/", {"date": TOMORROW})
    assert len(answer.data) == 1, "Sara's booking is gone from the board"


def signed_in():
    """Without signing in, nobody can cancel"""
    from rest_framework.test import APIClient

    booking = booked(person(), room())
    expect(cancel(APIClient(), booking), 401, "cancel without signing in")


def started():
    """A meeting that has started cannot be cancelled"""
    sara = person()
    booking = booked(sara, room())
    Booking.objects.update(date=TOMORROW - timedelta(days=2))
    expect(cancel(sara, booking), 409, "cancel yesterday's meeting")


def twice():
    """A booking can be cancelled only once"""
    sara = person()
    booking = booked(sara, room())
    expect(cancel(sara, booking), 200, "the first time")
    expect(cancel(sara, booking), 409, "the second time")


def board():
    """A cancelled booking is off the board, but still in My bookings"""
    sara = person()
    expect(cancel(sara, booked(sara, room())), 200, "cancel")
    assert not sara.get("/api/bookings/", {"date": TOMORROW}).data, "the board still shows it"
    kept = expect(sara.get("/api/bookings/mine/"), 200, "My bookings").data
    assert [b.get("cancelled") for b in kept] == [True], "My bookings does not show it as cancelled"


def report():
    """Both reports count it as cancelled, without its minutes"""
    sara, focus_room = person(), room()
    booked(sara, focus_room, "10:00", "11:00")
    expect(cancel(sara, booked(sara, focus_room, "14:00", "16:00")), 200, "cancel")
    for kind in ("day", "week"):
        answer = expect(sara.get(f"/api/reports/{kind}/", {"date": TOMORROW}), 200, kind)
        row = answer.data[0]
        found = {key: row.get(key) for key in ("meetings", "cancelled", "minutes")}
        want = {"meetings": 1, "cancelled": 1, "minutes": 60}
        assert found == want, f"{kind} report: expected {want}, got {found}"


CHECKS = [mine, not_mine, signed_in, started, twice, board, report]
