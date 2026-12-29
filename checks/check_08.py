from datetime import timedelta

from apps.bookings.models import Booking
from tools import TOMORROW, booked, expect, person, room


def repeat(api, room, weeks=3, start="10:00", end="11:00", day=TOMORROW):
    data = {"room": room.id, "title": "Weekly", "date": day, "start": start, "end": end}
    return api.post("/api/bookings/repeat/", {**data, "weeks": weeks})


def week(number):
    return TOMORROW + timedelta(weeks=number)


def works():
    """Three weeks become three bookings, always on the same weekday"""
    answer = expect(repeat(person(), room()), 201, "3 weeks")
    days = [str(b["date"]) for b in answer.data["booked"]]
    assert days == [str(week(n)) for n in range(3)], f"wrong days: {days}"
    assert Booking.objects.count() == 3, "the bookings are not in the database"


def taken():
    """A week that is taken is left out and named with a reason"""
    omar, sara, focus_room = person("omar"), person("sara"), room()
    booked(omar, focus_room, "10:30", "12:00", day=week(1))
    answer = expect(repeat(sara, focus_room), 201, "3 weeks, one is taken")
    assert len(answer.data["booked"]) == 2, "the two free weeks should be booked"
    missing = answer.data["not_possible"]
    assert [str(m["date"]) for m in missing] == [str(week(1))], f"not_possible: {missing}"
    assert missing[0].get("reason"), "the reason is missing"


def nothing():
    """No week possible: 409, and nothing is booked"""
    omar, sara, focus_room = person("omar"), person("sara"), room()
    for number in range(2):
        booked(omar, focus_room, day=week(number))
    expect(repeat(sara, focus_room, weeks=2), 409, "both weeks are taken")
    assert Booking.objects.count() == 2, "something was booked"


def limits():
    """Only 2 to 12 weeks"""
    sara, focus_room = person(), room()
    for weeks in (1, 13, 0, "many"):
        expect(repeat(sara, focus_room, weeks=weeks), 400, f"{weeks} weeks")
    expect(repeat(sara, focus_room, weeks=12), 201, "12 weeks")


def rules():
    """The rules for a single booking count too"""
    sara, focus_room = person(), room()
    expect(repeat(sara, focus_room, start="07:00", end="08:30"), 409, "before the building opens")
    expect(repeat(sara, room("Training Room", repair_note="Broken")), 409, "a room under repair")


def alone():
    """Cancelling one week keeps the others"""
    sara = person()
    first = expect(repeat(sara, room()), 201, "3 weeks").data["booked"][0]
    expect(sara.post(f"/api/bookings/{first['id']}/cancel/"), 200, "cancel one week")
    left = [b for b in sara.get("/api/bookings/mine/").data if not b["cancelled"]]
    assert len(left) == 2, f"expected 2 bookings, got {len(left)}"


def signed_in():
    """Without signing in, nobody can repeat a booking"""
    from rest_framework.test import APIClient

    expect(repeat(APIClient(), room()), 401, "without signing in")


CHECKS = [works, taken, nothing, limits, rules, alone, signed_in]
