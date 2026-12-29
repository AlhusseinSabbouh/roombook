"""People, rooms and bookings that all tests can use."""

from datetime import date, time, timedelta

import pytest
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from apps.bookings.models import Booking
from apps.rooms.models import Room


@pytest.fixture(autouse=True)
def quick_passwords(settings):
    """Real password hashing is slow on purpose. Tests do not need that."""
    settings.PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]


def person(name):
    username = name.lower()
    return User.objects.create_user(
        username, f"{username}@example.com", "demo12345", first_name=name
    )


def signed_in(user):
    client = APIClient()
    client.credentials(HTTP_AUTHORIZATION=f"Token {Token.objects.create(user=user).key}")
    return client


@pytest.fixture
def sara(db):
    return person("Sara")


@pytest.fixture
def omar(db):
    return person("Omar")


@pytest.fixture
def api(sara):
    """The app as Sara sees it."""
    return signed_in(sara)


@pytest.fixture
def api_of_omar(omar):
    return signed_in(omar)


@pytest.fixture
def focus_room(db):
    return Room.objects.create(name="Focus Room", seats=4, color="#0B5D5E")


@pytest.fixture
def tomorrow():
    return date.today() + timedelta(days=1)


@pytest.fixture
def standup(focus_room, sara, tomorrow):
    return Booking.objects.create(
        room=focus_room,
        booked_by=sara,
        title="Stand-up",
        date=tomorrow,
        start=time(9, 0),
        end=time(9, 30),
    )
