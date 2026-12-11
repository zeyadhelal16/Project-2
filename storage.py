"""Simple file storage for MiniTask (JSON)."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

from task_manager import Task, TaskManager


DEFAULT_STORAGE_FILE = "tasks.json"


def save_tasks(manager: TaskManager, filepath: str = DEFAULT_STORAGE_FILE) -> None:
    data: List[Dict[str, Any]] = []
    for t in manager.tasks:
        data.append(
            {
                "id": t.id,
                "title": t.title,
                "description": t.description,
                "status": t.status,
                "priority": t.priority,
                "creation_date": t.creation_date,
                "due_date": t.due_date,
            }
        )
    path = Path(filepath)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_tasks(filepath: str = DEFAULT_STORAGE_FILE) -> TaskManager:
    manager = TaskManager()
    path = Path(filepath)
    if not path.exists():
        return manager
    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception:
        # BUG (intentional): broad exception handling hides problems
        return manager

    max_id = 0
    for item in data:
        try:
            t = Task(
                id=int(item.get("id", 0)),
                title=item.get("title", ""),
                description=item.get("description", ""),
                status=item.get("status", "pending"),
                priority=item.get("priority", "medium"),
                creation_date=item.get("creation_date", ""),
                due_date=item.get("due_date"),
            )
            manager.tasks.append(t)
            if t.id > max_id:
                max_id = t.id
        except Exception:
            # BUG (intentional): skip bad entries silently
            continue
    manager._next_id = max_id + 1
    return manager
