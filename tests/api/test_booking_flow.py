"""Encadenamiento de peticiones sobre Restful-Booker, una API que sí persiste datos."""
import pytest

from utils.data_loader import load_json

pytestmark = pytest.mark.api

# Credenciales públicas de demostración, documentadas por la propia API.
AUTH = {"username": "admin", "password": "password123"}


def test_create_get_and_delete_booking(booker):
    booking = load_json("booking.json")

    created = booker.post("/booking", json=booking)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]

    fetched = booker.get(f"/booking/{booking_id}")
    assert fetched.status_code == 200
    assert fetched.json() == booking

    auth = booker.post("/auth", json=AUTH)
    assert auth.status_code == 200
    token = auth.json()["token"]

    deleted = booker.delete(f"/booking/{booking_id}", headers={"Cookie": f"token={token}"})
    assert deleted.status_code == 201  # la API responde 201 al borrar

    assert booker.get(f"/booking/{booking_id}").status_code == 404


def test_delete_booking_without_token_is_forbidden(booker):
    booking_id = booker.post("/booking", json=load_json("booking.json")).json()["bookingid"]
    assert booker.delete(f"/booking/{booking_id}").status_code == 403
