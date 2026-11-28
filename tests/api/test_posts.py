"""Pruebas sobre JSONPlaceholder (https://jsonplaceholder.typicode.com)."""
import pytest

from utils.data_loader import load_json

pytestmark = pytest.mark.api

POSTS = load_json("posts.json")
POST_SCHEMA = {"userId": int, "id": int, "title": str, "body": str}


def assert_schema(payload, schema):
    assert set(payload) == set(schema)
    for key, expected_type in schema.items():
        assert isinstance(payload[key], expected_type), f"'{key}' no es {expected_type.__name__}"


def test_get_post(api):
    response = api.get("/posts/1")
    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]
    assert_schema(response.json(), POST_SCHEMA)
    assert response.json()["id"] == 1


def test_get_posts_filtered_by_user(api):
    response = api.get("/posts", params={"userId": 1})
    assert response.status_code == 200
    posts = response.json()
    assert posts
    assert all(post["userId"] == 1 for post in posts)


@pytest.mark.parametrize("payload", POSTS)
def test_create_post(api, payload):
    # JSONPlaceholder simula la escritura: responde 201 pero no persiste el recurso.
    response = api.post("/posts", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert isinstance(body["id"], int)
    assert {key: body[key] for key in payload} == payload


def test_delete_post(api):
    response = api.delete("/posts/1")
    assert response.status_code == 200
    assert response.json() == {}


def test_get_nonexistent_post_returns_404(api):
    response = api.get("/posts/999999")
    assert response.status_code == 404
    assert response.json() == {}
