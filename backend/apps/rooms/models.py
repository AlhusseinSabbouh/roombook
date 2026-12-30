from django.db import models


class Room(models.Model):
    name = models.CharField(max_length=40, unique=True)
    seats = models.PositiveIntegerField()
    has_screen = models.BooleanField(default=False)
    color = models.CharField(max_length=7)
    repair_note = models.CharField(max_length=100, blank=True)  # Empty: the room can be used.

    class Meta:
        ordering = ["seats"]

    def __str__(self):
        return self.name
