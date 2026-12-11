"""PyTest tests for MiniTask (educational).

NOTE: Some tests below are EXPECTED TO FAIL in the intentionally buggy version.
Do not fix implementation just to make these pass during early exercises.
"""
from __future__ import annotations

import pytest

from task_manager import TaskManager


def test_add_task_normal():
    tm = TaskManager()
    t = tm.add_task("Buy milk", description="2 liters", status="pending", priority="high", due_date="2026-12-31")
    assert t.id == 1
    assert t.title == "Buy milk"
    assert t.description == "2 liters"
    assert t.status == "pending"
    assert t.priority == "high"
    assert t.due_date == "2026-12-31"


def test_count_tasks_after_adding_two():
    tm = TaskManager()
    tm.add_task("Task A")
    tm.add_task("Task B")
    # Expected correct behavior: count is 2
    assert tm.count_tasks() == 2


def test_remove_task_by_id():
    tm = TaskManager()
    t1 = tm.add_task("Task A")
    t2 = tm.add_task("Task B")
    removed = tm.delete_task(t1.id)
    assert removed is True
    ids = [t.id for t in tm.list_tasks()]
    assert t1.id not in ids
    assert t2.id in ids


def test_add_task_empty_title_should_be_rejected():
    tm = TaskManager()
    with pytest.raises(ValueError):
        tm.add_task("")


def test_add_task_spaces_only_title_should_be_rejected():
    tm = TaskManager()
    with pytest.raises(ValueError):
        tm.add_task("   ")


def test_search_finds_title_substring():
    tm = TaskManager()
    tm.add_task("Write report", description="Q4 summary")
    tm.add_task("Buy groceries")
    results = tm.search_tasks("report")
    assert len(results) == 1
    assert results[0].title == "Write report"
