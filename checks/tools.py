"""Helpers for the checks: people, rooms and requests."""

from datetime import date, timedelta

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from apps.rooms.models import Room

TOMORROW = date.today() + timedelta(days=1)


def room(name="Focus Room", **fields):
    return Room.objects.create(name=name, seats=4, color="#0B5D5E", **fields)


def person(name="sara"):
    """The app as this person sees it, signed in."""
    api = APIClient(raise_request_exception=False)
    user, _created = User.objects.get_or_create(
        username=name, defaults={"first_name": name.title(), "email": f"{name}@example.com"}
    )
    api.credentials(HTTP_AUTHORIZATION=f"Token {Token.objects.get_or_create(user=user)[0]}")
    return api


def book(api, room, start="10:00", end="11:00", day=TOMORROW, **fields):
    data = {"room": room.id, "title": "Meeting", "date": day}
    return api.post("/api/bookings/", {**data, "start": start, "end": end, **fields})


def booked(api, room, *arguments, **fields):
    """Book, and be sure that it worked."""
    answer = book(api, room, *arguments, **fields)
    expect(answer, 201, "a normal booking")
    return answer.data


def expect(answer, status, what):
    if answer.status_code != status:
        data = getattr(answer, "data", None) or {}
        detail = data.get("detail", data) if isinstance(data, dict) else ""
        more = f" ({detail})" if detail else ""
        raise AssertionError(f"{what}: expected {status}, got {answer.status_code}{more}"[:300])
    return answer
