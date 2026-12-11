"""Flask web API for MiniTask.

The routes are a thin HTTP layer over the existing ``TaskManager`` and
``storage`` helpers. Business logic and the intentional maintenance bugs stay
in ``task_manager.py`` and are intentionally not reimplemented here.
"""
from __future__ import annotations

import os
import threading
from typing import Any, Dict, Optional, Tuple

from flask import Flask, Response, jsonify, request, send_from_directory

from storage import DEFAULT_STORAGE_FILE, load_tasks, save_tasks
from task_manager import Task, TaskManager


def task_to_dict(task: Task) -> Dict[str, Any]:
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "creation_date": task.creation_date,
        "due_date": task.due_date,
    }


def create_app(storage_path: Optional[str] = None) -> Flask:
    storage_file = storage_path or os.environ.get(
        "MINITASK_STORAGE_FILE", DEFAULT_STORAGE_FILE
    )
    manager: TaskManager = load_tasks(storage_file)
    lock = threading.Lock()

    app = Flask(__name__, static_folder="frontend", static_url_path="/static")
    app.json.sort_keys = False

    def json_error(message: str, status: int) -> Tuple[Response, int]:
        return jsonify(error=message), status

    def json_body() -> Tuple[Optional[Dict[str, Any]], Optional[Tuple[Response, int]]]:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return None, json_error("Request body must be a JSON object.", 400)
        return data, None

    def persist() -> Optional[Tuple[Response, int]]:
        try:
            save_tasks(manager, storage_file)
            return None
        except Exception as exc:
            return json_error(f"Could not save tasks: {exc}", 500)

    @app.get("/")
    def index() -> Response:
        return send_from_directory(app.static_folder, "index.html")

    @app.get("/api/tasks")
    def list_tasks() -> Response:
        status = request.args.get("status")
        with lock:
            tasks = (
                manager.filter_by_status(status)
                if status is not None
                else manager.list_tasks()
            )
        return jsonify(tasks=[task_to_dict(task) for task in tasks])

    @app.get("/api/tasks/count")
    def count_tasks() -> Response:
        with lock:
            count = manager.count_tasks()
        return jsonify(count=count)

    @app.get("/api/tasks/stats")
    def task_stats() -> Response:
        with lock:
            total = manager.count_tasks()
            completed = len(manager.filter_by_status("completed"))
            pending = len(manager.filter_by_status("pending"))
        return jsonify(total=total, completed=completed, pending=pending)

    @app.get("/api/tasks/search")
    def search_tasks() -> Response:
        keyword = request.args.get("q")
        if keyword is None:
            return json_error("Query parameter 'q' is required.", 400)
        with lock:
            results = manager.search_tasks(keyword)
        return jsonify(query=keyword, tasks=[task_to_dict(task) for task in results])

    @app.get("/api/tasks/<int:task_id>")
    def get_task(task_id: int) -> Response:
        with lock:
            task = manager.get_task_by_id(task_id)
        if task is None:
            return json_error(f"Task {task_id} was not found.", 404)
        return jsonify(task=task_to_dict(task))

    @app.post("/api/tasks")
    def add_task() -> Response:
        data, error = json_body()
        if error is not None:
            return error
        if "title" not in data:
            return json_error("Field 'title' is required.", 400)

        title = data["title"]
        description = data.get("description", "")
        status = data.get("status", "pending")
        priority = data.get("priority", "medium")
        due_date = data.get("due_date")

        if not isinstance(title, str):
            return json_error("Field 'title' must be a string.", 400)
        if not isinstance(description, str):
            return json_error("Field 'description' must be a string.", 400)
        if not isinstance(status, str):
            return json_error("Field 'status' must be a string.", 400)
        if not isinstance(priority, str):
            return json_error("Field 'priority' must be a string.", 400)
        if due_date is not None and not isinstance(due_date, str):
            return json_error("Field 'due_date' must be a string or null.", 400)

        with lock:
            task = manager.add_task(title, description, status, priority, due_date)
            save_error = persist()
        if save_error is not None:
            return save_error
        return jsonify(task=task_to_dict(task)), 201

    @app.put("/api/tasks/<int:task_id>")
    def update_task(task_id: int) -> Response:
        data, error = json_body()
        if error is not None:
            return error

        allowed = ("title", "description", "status", "priority", "due_date")
        updates = {key: data[key] for key in allowed if key in data}
        if not updates:
            return json_error(
                "Provide at least one of: title, description, status, priority, due_date.",
                400,
            )

        for key in ("title", "description", "status", "priority"):
            if key in updates and not isinstance(updates[key], str):
                return json_error(f"Field '{key}' must be a string.", 400)
        if (
            "due_date" in updates
            and updates["due_date"] is not None
            and not isinstance(updates["due_date"], str)
        ):
            return json_error("Field 'due_date' must be a string or null.", 400)

        with lock:
            task = manager.get_task_by_id(task_id)
            if task is None:
                return json_error(f"Task {task_id} was not found.", 404)
            updated = manager.edit_task(task_id, **updates)
            if not updated:
                return json_error(f"Task {task_id} was not found.", 404)
            save_error = persist()
            task = manager.get_task_by_id(task_id)
        if save_error is not None:
            return save_error
        return jsonify(task=task_to_dict(task))

    @app.delete("/api/tasks/<int:task_id>")
    def delete_task(task_id: int) -> Response:
        with lock:
            deleted = manager.delete_task(task_id)
            if not deleted:
                return json_error(f"Task {task_id} was not found.", 404)
            save_error = persist()
        if save_error is not None:
            return save_error
        return jsonify(deleted=True, id=task_id)

    @app.post("/api/tasks/<int:task_id>/complete")
    def complete_task(task_id: int) -> Response:
        with lock:
            updated = manager.mark_completed(task_id)
            if not updated:
                return json_error(f"Task {task_id} was not found.", 404)
            save_error = persist()
            task = manager.get_task_by_id(task_id)
        if save_error is not None:
            return save_error
        return jsonify(task=task_to_dict(task))

    @app.post("/api/tasks/<int:task_id>/pending")
    def pending_task(task_id: int) -> Response:
        with lock:
            updated = manager.mark_pending(task_id)
            if not updated:
                return json_error(f"Task {task_id} was not found.", 404)
            save_error = persist()
            task = manager.get_task_by_id(task_id)
        if save_error is not None:
            return save_error
        return jsonify(task=task_to_dict(task))

    @app.errorhandler(404)
    def not_found(_error: Any) -> Tuple[Response, int]:
        if request.path.startswith("/api/"):
            return json_error("API endpoint not found.", 404)
        return json_error("Not found.", 404)

    @app.errorhandler(405)
    def method_not_allowed(_error: Any) -> Tuple[Response, int]:
        return json_error("Method not allowed for this endpoint.", 405)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True, use_reloader=False)
