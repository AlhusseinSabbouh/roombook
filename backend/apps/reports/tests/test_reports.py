from datetime import date, time

import pytest

from apps.bookings.models import Booking

MONDAY = date(2027, 1, 4)


@pytest.fixture
def two_meetings(focus_room, sara):
    """30 and 60 minutes on one Monday."""
    for start, end in [(time(9, 0), time(9, 30)), (time(10, 0), time(11, 0))]:
        Booking.objects.create(
            room=focus_room, booked_by=sara, title="Meeting", date=MONDAY, start=start, end=end
        )


@pytest.mark.parametrize("kind", ["day", "week"])
def test_a_report(api, two_meetings, kind):
    row = api.get(f"/api/reports/{kind}/", {"date": MONDAY}).data[0]
    assert (row["room"], row["meetings"], row["minutes"], row["average"]) == ("Focus Room", 2, 90, 45)
