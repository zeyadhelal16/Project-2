"""Task model and TaskManager for MiniTask (intentionally buggy educational version)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import List, Optional


@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    status: str = "pending"  # expected: "pending" or "completed"
    priority: str = "medium"  # expected: "low", "medium", "high"
    creation_date: str = field(default_factory=lambda: date.today().isoformat())
    due_date: Optional[str] = None  # ISO format YYYY-MM-DD


class TaskManager:
    """Manages tasks in memory. NOTE: This version contains intentional bugs for learning."""

    def __init__(self) -> None:
        self.tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(
            
        self,
        title: str,
        description: str = "",
        status: str = "pending",
        priority: str = "medium",
        due_date: Optional[str] = None,
    ) -> Task:

        if not title.strip():
            raise ValueError("Task title cannot be empty")
        # BUG (intentional): no validation for empty title or whitespace-only title
        # BUG (intentional): accepts almost any status/priority without validation in some cases
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            status=status,
            priority=priority,
            due_date=due_date,
        )
        self.tasks.append(task)
        self._next_id += 1
        # BUG (intentional): "duplicate tasks" handling is inconsistent (allows duplicates silently)
        return task

    def list_tasks(self) -> List[Task]:
        return list(self.tasks)

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        for t in self.tasks:
            if t.id == task_id:
                return t
        return None

    def count_tasks(self) -> int:
        # BUG (intentional): off-by-one style bug in counting
        return len(self.tasks) 
    
    # - 1 if len(self.tasks) > 0 else 0

    def delete_task(self, task_id: int) -> bool:
        # BUG (intentional): deletes wrong task in some situations
        # If tasks list has gaps or if iterating incorrectly, can remove wrong item.
        for i, t in enumerate(self.tasks):
            if t.id == task_id:
                # BUG: removes by index using a flawed approach in some edge cases
                del self.tasks[i]
                return True
        return False

    def edit_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        due_date: Optional[str] = None,
    ) -> bool:
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        # BUG (intentional, regression risk): assigning without care can break other logic
        if title is not None:
            # BUG: allows empty/whitespace title when editing (no validation)
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            task.status = status  # no validation
        if priority is not None:
            task.priority = priority  # no validation
        if due_date is not None:
            task.due_date = due_date
        return True

    def search_tasks(self, keyword: str) -> List[Task]:
        # BUG (intentional): incomplete results for special characters / case handling issues
        if keyword is None:
            return []
        results: List[Task] = []
        kw = keyword
        for t in self.tasks:
            # BUG: only checks title, misses description in many practical searches? Or logic flaw
            if kw in t.title:
                results.append(t)
            # BUG: does not search in description reliably (missing results)
        return results

    def filter_by_status(self, status: str) -> List[Task]:
        # BUG (intentional): incorrect handling for unexpected status casing/values
        results: List[Task] = []
        for t in self.tasks:
            if t.status == status:
                results.append(t)
        return results

    def sort_by_due_date(self, descending: bool = False) -> List[Task]:
        # BUG (intentional): sorting by due date produces incorrect results
        # Treats None badly, and string compare can be wrong in some cases; also logic bug
        def sort_key(task: Task):
            if task.due_date is None:
                # BUG: pushes None to weird positions inconsistently
                return "9999-12-31"
            return task.due_date  # string compare works for ISO but edge cases mishandled

        try:
            self.tasks.sort(key=sort_key, reverse=descending)
        except Exception:
            # BUG (intentional): swallow exceptions incorrectly
            pass
        return list(self.tasks)

    def mark_completed(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        task.status = "completed"
        return True

    def mark_pending(self, task_id: int) -> bool:
        task = self.get_task_by_id(task_id)
        if task is None:
            return False
        task.status = "pending"
        return True

    def clear_all(self) -> None:
        self.tasks = []
        self._next_id = 1

    def validate_task_fields(self, title: str, status: str, priority: str) -> bool:
        # BUG (intentional): missing/incorrect validation logic
        if title is None:
            return False
        # BUG: does not reject empty or spaces-only titles properly
        if len(title) == 0:
            return False
        # allows spaces-only? no explicit check -> returns True (bug)
        return True

    def find_duplicates_by_title(self) -> List[Task]:
        # BUG (intentional): incorrect handling of duplicate tasks reporting
        seen = set()
        dupes: List[Task] = []
        for t in self.tasks:
            if t.title in seen:
                dupes.append(t)
            else:
                seen.add(t.title)
        return dupes
