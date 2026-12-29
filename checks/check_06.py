import ast
from datetime import timedelta
from pathlib import Path

from tools import TOMORROW, booked, expect, person, room
from versions import ROOT, tests_pass

# A Monday, so that all days of the example are in the same week.
MONDAY = TOMORROW + timedelta(days=7 - TOMORROW.weekday())


def example():
    """Three meetings of 30, 30 and 45 minutes in the Focus Room, one cancelled, and an empty room."""
    sara, focus_room = person(), room()
    room("Empty")
    booked(sara, focus_room, "09:00", "09:30", day=MONDAY)
    booked(sara, focus_room, "10:00", "10:30", day=MONDAY)
    booked(sara, focus_room, "11:00", "11:45", day=MONDAY)
    lost = booked(sara, focus_room, "13:00", "15:00", day=MONDAY)
    expect(sara.post(f"/api/bookings/{lost['id']}/cancel/"), 200, "cancel")
    booked(sara, focus_room, "09:00", "10:01", day=MONDAY + timedelta(days=2))
    return sara


def report(api, kind, day=MONDAY):
    data = expect(api.get(f"/api/reports/{kind}/", {"date": day}), 200, f"{kind} report").data
    return [tuple(row[key] for key in FIELDS) for row in data]


FIELDS = ("room", "meetings", "cancelled", "minutes", "average")


def day_same():
    """The day report answers the same as before"""
    found = report(example(), "day")
    want = [("Focus Room", 3, 1, 105, 35), ("Empty", 0, 0, 0, 0)]
    assert found == want, f"expected {want}, got {found}"


def day_rounds():
    """The day report still rounds the average"""
    sara, focus_room = person(), room()
    booked(sara, focus_room, "09:00", "09:30", day=MONDAY)
    booked(sara, focus_room, "10:00", "10:30", day=MONDAY)
    booked(sara, focus_room, "11:00", "11:32", day=MONDAY)
    average = report(sara, "day")[0][4]
    assert average == 31, f"92 minutes in 3 meetings: expected 31, got {average}"


def week_same():
    """The week report answers the same as before, without empty rooms"""
    found = report(example(), "week")
    want = [("Focus Room", 4, 1, 166, 41)]
    assert found == want, f"expected {want}, got {found}"


def week_error():
    """The week report has no error 500 when every booking is cancelled"""
    sara = person()
    booking = booked(sara, room(), day=MONDAY)
    expect(sara.post(f"/api/bookings/{booking['id']}/cancel/"), 200, "cancel")
    assert report(sara, "week") == [("Focus Room", 0, 1, 0, 0)], f"got {report(sara, 'week')}"


def one_calculation():
    """The minutes are counted in only one place, and every name says something"""
    tree = ast.parse(Path(ROOT / "backend/apps/reports/services.py").read_text(encoding="utf-8"))
    # The start and the end of one booking need .hour twice. The copy needs it four times.
    hours = [node for node in ast.walk(tree) if isinstance(node, ast.Attribute) and node.attr == "hour"]
    assert len(hours) <= 2, "the same calculation still stands there twice"
    names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name) and len(node.id) == 1}
    assert not names, f"these names say nothing: {', '.join(sorted(names))}"


def green():
    """All tests are green"""
    assert tests_pass("apps/reports/services.py"), "a test is red: python lab.py test"


CHECKS = [day_same, day_rounds, week_same, week_error, one_calculation, green]
