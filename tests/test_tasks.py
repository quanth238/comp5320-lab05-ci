"""HTTP contract tests for task pagination."""

import pytest
from fastapi.testclient import TestClient
from httpx import Response

from tasks_api.app import app

client = TestClient(app)


def ids(response: Response) -> list[int]:
    return [task["id"] for task in response.json()]


def test_default_page_returns_first_50():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert ids(response) == list(range(1, 51))


def test_first_page_returns_1_to_20():
    response = client.get("/tasks?page=1&size=20")
    assert response.status_code == 200
    assert ids(response) == list(range(1, 21))


def test_second_page_returns_21_to_40():
    response = client.get("/tasks?page=2&size=20")
    assert response.status_code == 200
    assert ids(response) == list(range(21, 41))


def test_last_page_returns_101_to_120():
    response = client.get("/tasks?page=3&size=50")
    assert response.status_code == 200
    assert ids(response) == list(range(101, 121))


def test_page_beyond_tasks_returns_empty_list():
    response = client.get("/tasks?page=4&size=50")
    assert response.status_code == 200
    assert response.json() == []


@pytest.mark.parametrize("size", [1, 100])
def test_valid_size_boundaries_are_inclusive(size: int):
    response = client.get("/tasks", params={"size": size})
    assert response.status_code == 200
    assert ids(response) == list(range(1, size + 1))


def test_page_zero_rejected():
    response = client.get("/tasks?page=0")
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["query", "page"]


@pytest.mark.parametrize("size", [0, 101])
def test_invalid_sizes_rejected(size: int):
    response = client.get("/tasks", params={"size": size})
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["query", "size"]


@pytest.mark.parametrize(("parameter", "value"), [("page", "1.5"), ("size", "abc")])
def test_non_integer_query_values_rejected(parameter: str, value: str):
    response = client.get("/tasks", params={parameter: value})
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"] == ["query", parameter]
