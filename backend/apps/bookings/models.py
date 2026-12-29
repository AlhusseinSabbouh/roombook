from django.conf import settings
from django.db import models

from apps.rooms.models import Room


class Booking(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="bookings")
    booked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="bookings"
    )
    title = models.CharField(max_length=60)
    date = models.DateField()
    start = models.TimeField()
    end = models.TimeField()

    class Meta:
        ordering = ["date", "start"]

    def __str__(self):
        return f"{self.title}, {self.room}, {self.date} {self.start:%H:%M}"
