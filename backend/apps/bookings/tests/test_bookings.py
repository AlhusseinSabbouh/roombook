from datetime import timedelta

import pytest

from apps.bookings.models import Booking


@pytest.fixture
def book(api, focus_room, tomorrow):
    """Sara books the Focus Room tomorrow from 10 to 11, unless the test says something else."""

    def send(**changes):
        data = {
            "room": focus_room.id,
            "title": "Budget",
            "date": tomorrow,
            "start": "10:00",
            "end": "11:00",
        }
        return api.post("/api/bookings/", {**data, **changes})

    return send


def test_the_bookings_of_one_day(api, standup, tomorrow):
    answer = api.get("/api/bookings/", {"date": tomorrow})
    assert [booking["title"] for booking in answer.data] == ["Stand-up"]
    assert answer.data[0]["start"] == "09:00"
    assert answer.data[0]["booked_by"] == "Sara"


def test_the_list_needs_a_day(api):
    assert api.get("/api/bookings/").status_code == 400


def test_a_room_can_be_booked(book, focus_room, sara):
    answer = book()
    assert answer.status_code == 201
    assert answer.data["booked_by"] == "Sara"
    booking = Booking.objects.get()
    assert (booking.room, booking.booked_by, booking.title) == (focus_room, sara, "Budget")


def test_nobody_books_in_the_name_of_somebody_else(book, sara, omar):
    book(booked_by=omar.id)
    assert Booking.objects.get().booked_by == sara


@pytest.mark.parametrize(
    "start, end, status",
    [
        ("08:00", "18:00", 201),  # The whole day.
        ("07:59", "09:00", 409),
        ("17:00", "18:01", 409),
        ("11:00", "10:00", 409),
        ("10:00", "10:00", 409),
        ("soon", "10:00", 400),
    ],
)
def test_the_times(book, start, end, status):
    assert book(start=start, end=end).status_code == status


def test_a_meeting_cannot_start_in_the_past(book, tomorrow):
    assert book(date=tomorrow - timedelta(days=2)).status_code == 409


def test_a_room_under_repair_cannot_be_booked(book, focus_room):
    focus_room.repair_note = "Broken lamp"
    focus_room.save()
    answer = book()
    assert answer.status_code == 409
    assert "Broken lamp" in answer.data["detail"]


def test_a_booking_needs_a_title(book):
    assert book(title="").status_code == 400
    assert not Booking.objects.exists()
