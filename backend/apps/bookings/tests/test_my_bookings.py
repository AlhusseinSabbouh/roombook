from datetime import timedelta


def rename(api, booking, title="Daily"):
    return api.post(f"/api/bookings/{booking.id}/rename/", {"title": title})


def test_my_bookings_are_only_mine(api, api_of_omar, standup):
    assert [booking["title"] for booking in api.get("/api/bookings/mine/").data] == ["Stand-up"]
    assert api_of_omar.get("/api/bookings/mine/").data == []


def test_i_can_rename_my_booking(api, standup):
    assert rename(api, standup).data["title"] == "Daily"
    standup.refresh_from_db()
    assert standup.title == "Daily"


def test_nobody_else_can_rename_it(api_of_omar, standup):
    assert rename(api_of_omar, standup).status_code == 404
    standup.refresh_from_db()
    assert standup.title == "Stand-up"


def test_a_meeting_that_has_started_keeps_its_title(api, standup):
    standup.date -= timedelta(days=2)
    standup.save()
    assert rename(api, standup).status_code == 409
