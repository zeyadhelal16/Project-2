"""Integration tests for the MiniTask Flask API.

These tests exercise the HTTP layer only. They intentionally avoid asserting
the three educational backend bugs, which remain covered by test_minitask.py.
"""
from __future__ import annotations

import pytest

from app import create_app


@pytest.fixture()
def client(tmp_path):
    storage_file = tmp_path / "tasks.json"
    app = create_app(str(storage_file))
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_list_tasks_starts_empty(client):
    response = client.get("/api/tasks")
    assert response.status_code == 200
    assert response.get_json()["tasks"] == []


def test_task_lifecycle_through_api(client):
    created = client.post(
        "/api/tasks",
        json={
            "title": "Write report",
            "description": "Q4 summary",
            "status": "pending",
            "priority": "high",
            "due_date": "2026-12-31",
        },
    )
    assert created.status_code == 201
    task = created.get_json()["task"]
    task_id = task["id"]
    assert task["title"] == "Write report"
    assert task["description"] == "Q4 summary"
    assert task["priority"] == "high"
    assert task["due_date"] == "2026-12-31"

    listed = client.get("/api/tasks")
    assert listed.status_code == 200
    assert [item["id"] for item in listed.get_json()["tasks"]] == [task_id]

    fetched = client.get(f"/api/tasks/{task_id}")
    assert fetched.status_code == 200
    assert fetched.get_json()["task"]["title"] == "Write report"

    updated = client.put(
        f"/api/tasks/{task_id}",
        json={"title": "Write final report", "priority": "medium"},
    )
    assert updated.status_code == 200
    assert updated.get_json()["task"]["title"] == "Write final report"
    assert updated.get_json()["task"]["priority"] == "medium"

    completed = client.post(f"/api/tasks/{task_id}/complete")
    assert completed.status_code == 200
    assert completed.get_json()["task"]["status"] == "completed"

    pending = client.post(f"/api/tasks/{task_id}/pending")
    assert pending.status_code == 200
    assert pending.get_json()["task"]["status"] == "pending"

    deleted = client.delete(f"/api/tasks/{task_id}")
    assert deleted.status_code == 200
    assert deleted.get_json()["deleted"] is True

    missing = client.get(f"/api/tasks/{task_id}")
    assert missing.status_code == 404


def test_search_and_status_filters(client):
    client.post("/api/tasks", json={"title": "Write report", "status": "pending"})
    client.post("/api/tasks", json={"title": "Buy groceries", "status": "completed"})

    search = client.get("/api/tasks/search", query_string={"q": "report"})
    assert search.status_code == 200
    results = search.get_json()["tasks"]
    assert len(results) == 1
    assert results[0]["title"] == "Write report"

    completed = client.get("/api/tasks", query_string={"status": "completed"})
    assert completed.status_code == 200
    assert [item["title"] for item in completed.get_json()["tasks"]] == ["Buy groceries"]

    pending = client.get("/api/tasks", query_string={"status": "pending"})
    assert pending.status_code == 200
    assert [item["title"] for item in pending.get_json()["tasks"]] == ["Write report"]


def test_stats_and_count_endpoints_return_json(client):
    client.post("/api/tasks", json={"title": "One"})
    client.post("/api/tasks", json={"title": "Two"})

    stats = client.get("/api/tasks/stats")
    assert stats.status_code == 200
    body = stats.get_json()
    assert set(body) == {"total", "completed", "pending"}
    assert all(isinstance(body[key], int) for key in body)

    count = client.get("/api/tasks/count")
    assert count.status_code == 200
    assert isinstance(count.get_json()["count"], int)


def test_invalid_requests_return_clear_status_codes(client):
    assert client.post("/api/tasks", json={}).status_code == 400
    assert client.post("/api/tasks", json={"title": 123}).status_code == 400
    assert client.post("/api/tasks", data="not json", content_type="text/plain").status_code == 400
    assert client.put("/api/tasks/9999", json={"title": "Missing"}).status_code == 404
    assert client.delete("/api/tasks/9999").status_code == 404
    assert client.get("/api/tasks/search").status_code == 400
