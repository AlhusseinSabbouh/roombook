from tools import TOMORROW, booked, expect, person, room
from versions import tests_pass


def day(api):
    return expect(api.get("/api/reports/day/", {"date": TOMORROW}), 200, "the day report").data


def cancelled_only(api, focus_room):
    booking = booked(api, focus_room, "10:00", "11:00")
    expect(api.post(f"/api/bookings/{booking['id']}/cancel/"), 200, "cancel")


def fixed():
    """The day report works when every booking of a room is cancelled"""
    sara, focus_room = person(), room()
    cancelled_only(sara, focus_room)
    row = day(sara)[0]
    assert row["average"] == 0, f"the average should be 0, got {row['average']}"
    assert (row["meetings"], row["cancelled"]) == (0, 1), "it should count 0 meetings, 1 cancelled"


def others():
    """Rooms with meetings and rooms without bookings are right as before"""
    sara, focus_room = person(), room()
    room("Empty")
    cancelled_only(sara, focus_room)
    booked(sara, focus_room, "13:00", "13:30")
    booked(sara, focus_room, "14:00", "15:00")
    found = {row["room"]: (row["meetings"], row["average"]) for row in day(sara)}
    assert found == {"Focus Room": (2, 45), "Empty": (0, 0)}, f"got {found}"


def green():
    """All tests are green"""
    assert tests_pass("apps/reports/services.py"), "a test is red: python lab.py test"


CHECKS = [fixed, others, green]
