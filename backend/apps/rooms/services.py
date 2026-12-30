"""The rules for rooms. Views call these functions and contain no rules themselves."""

from datetime import time

from config.errors import RuleBroken

OPENS = time(8, 0)
CLOSES = time(18, 0)


def start_repair(room, note):
    if room.repair_note:
        raise RuleBroken(f"{room.name} is already under repair.")
    room.repair_note = note
    room.save()
    return room


def finish_repair(room):
    if not room.repair_note:
        raise RuleBroken(f"{room.name} is not under repair.")
    room.repair_note = ""
    room.save()
    return room
