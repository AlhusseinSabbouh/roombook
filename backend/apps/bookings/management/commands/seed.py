from datetime import date, time, timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from apps.bookings.models import Booking
from apps.rooms.models import Room

PASSWORD = "demo12345"
PEOPLE = ["Sara", "Omar", "Lina"]
ROOMS = [
    # name, seats, has a screen, color, repair note
    ("Focus Room", 4, False, "#0B5D5E", ""),
    ("Meeting Room", 6, True, "#1D4E9E", ""),
    ("Project Room", 8, True, "#F5B301", ""),
    ("Seminar Room", 12, True, "#B3261E", ""),
    ("Training Room", 20, True, "#5B2A86", "The screen is broken"),
]
MEETINGS = [
    # days from today, room, person, title, start, end
    (0, "Focus Room", "Lina", "One to one", "09:00", "09:30"),
    (0, "Focus Room", "Omar", "Interview", "11:00", "12:00"),
    (0, "Meeting Room", "Sara", "Stand-up", "09:00", "09:30"),
    (0, "Meeting Room", "Omar", "Budget", "13:00", "14:30"),
    (0, "Project Room", "Lina", "Design review", "10:00", "11:30"),
    (0, "Project Room", "Sara", "Customer call", "14:00", "15:00"),
    (0, "Seminar Room", "Sara", "Team planning", "15:00", "17:00"),
    (1, "Focus Room", "Sara", "One to one", "10:00", "10:30"),
    (1, "Meeting Room", "Sara", "Stand-up", "09:00", "09:30"),
    (1, "Project Room", "Omar", "Workshop", "09:00", "12:00"),
    (1, "Seminar Room", "Sara", "Demo day", "13:00", "15:00"),
    (2, "Meeting Room", "Sara", "Stand-up", "09:00", "09:30"),
    (2, "Seminar Room", "Omar", "Hiring round", "10:00", "12:00"),
]


class Command(BaseCommand):
    help = "Creates the rooms, the people and some meetings, if there are none."

    def handle(self, *args, **options):
        if Room.objects.exists():
            return
        User.objects.create_superuser("admin", "admin@example.com", PASSWORD, first_name="Admin")
        people = {}
        for name in PEOPLE:
            username = name.lower()
            people[name] = User.objects.create_user(
                username, f"{username}@example.com", PASSWORD, first_name=name
            )
        rooms = {}
        for name, seats, has_screen, color, repair_note in ROOMS:
            rooms[name] = Room.objects.create(
                name=name,
                seats=seats,
                has_screen=has_screen,
                color=color,
                repair_note=repair_note,
            )
        for days, room, person, title, start, end in MEETINGS:
            Booking.objects.create(
                room=rooms[room],
                booked_by=people[person],
                title=title,
                date=date.today() + timedelta(days=days),
                start=time.fromisoformat(start),
                end=time.fromisoformat(end),
            )
