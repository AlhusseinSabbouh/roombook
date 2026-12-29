def test_the_bookings_of_one_day(api, standup, tomorrow):
    answer = api.get("/api/bookings/", {"date": tomorrow})
    assert [booking["title"] for booking in answer.data] == ["Stand-up"]
    assert answer.data[0]["start"] == "09:00"
    assert answer.data[0]["booked_by"] == "Sara"


def test_the_list_needs_a_day(api):
    assert api.get("/api/bookings/").status_code == 400
