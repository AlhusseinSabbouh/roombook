def start_repair(api, room, note="Broken lamp"):
    return api.post(f"/api/rooms/{room.id}/start-repair/", {"note": note})


def test_the_list_of_rooms(api, focus_room):
    answer = api.get("/api/rooms/")
    assert answer.status_code == 200
    assert [room["name"] for room in answer.data] == ["Focus Room"]


def test_a_repair_needs_a_note(api, focus_room):
    assert start_repair(api, focus_room, note="").status_code == 400


def test_a_room_goes_into_repair(api, focus_room):
    assert start_repair(api, focus_room).status_code == 200
    focus_room.refresh_from_db()
    assert focus_room.repair_note == "Broken lamp"


def test_a_room_cannot_go_into_repair_twice(api, focus_room):
    start_repair(api, focus_room)
    assert start_repair(api, focus_room, note="Broken door").status_code == 409
    focus_room.refresh_from_db()
    assert focus_room.repair_note == "Broken lamp"
