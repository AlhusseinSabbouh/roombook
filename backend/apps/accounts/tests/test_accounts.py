from rest_framework.test import APIClient


def sign_in(password):
    data = {"username": "sara", "password": password}
    return APIClient().post("/api/accounts/sign-in/", data)


def test_sign_in(sara):
    answer = sign_in("demo12345")
    assert answer.status_code == 200
    assert answer.data["user"]["name"] == "Sara"


def test_a_wrong_password(sara):
    assert sign_in("wrong").status_code == 400


def test_who_am_i(api):
    assert api.get("/api/accounts/me/").data["username"] == "sara"


def test_nobody_looks_in_without_signing_in(db):
    for path in ("accounts/me/", "rooms/", "bookings/"):
        assert APIClient().get(f"/api/{path}").status_code == 401
