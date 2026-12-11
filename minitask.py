"""MiniTask CLI - Task Management System (educational, intentionally buggy)."""
from __future__ import annotations

import sys

from task_manager import TaskManager
from storage import load_tasks, save_tasks, DEFAULT_STORAGE_FILE


def print_menu() -> None:
    print("\n=== MiniTask ===")
    print("1. Add task")
    print("2. List tasks")
    print("3. Edit task")
    print("4. Delete task")
    print("5. Mark completed")
    print("6. Mark pending")
    print("7. Search tasks")
    print("8. Filter by status")
    print("9. Sort by due date")
    print("10. Count tasks")
    print("0. Exit")


def prompt(s: str) -> str:
    try:
        return input(s)
    except EOFError:
        return ""


def run_cli() -> None:
    manager = load_tasks(DEFAULT_STORAGE_FILE)
    while True:
        print_menu()
        choice = prompt("Choose: ").strip()
        if choice == "0":
            save_tasks(manager, DEFAULT_STORAGE_FILE)
            print("Saved. Bye.")
            break
        if choice == "1":
            title = prompt("Title: ")
            desc = prompt("Description: ")
            status = prompt("Status (pending/completed) [pending]: ").strip() or "pending"
            priority = prompt("Priority (low/medium/high) [medium]: ").strip() or "medium"
            due = prompt("Due date (YYYY-MM-DD) [none]: ").strip()
            due_date = due if due else None
            # BUG (intentional): allows empty title through silently
            t = manager.add_task(title, desc, status, priority, due_date)
            print(f"Added task id={t.id}")
        elif choice == "2":
            tasks = manager.list_tasks()
            if not tasks:
                print("No tasks.")
            for t in tasks:
                print(f"[{t.id}] {t.title} | {t.status} | {t.priority} | due={t.due_date}")
        elif choice == "3":
            tid = prompt("Task id: ").strip()
            try:
                tid_i = int(tid)
            except ValueError:
                print("Invalid id.")
                continue
            title = prompt("New title (blank to keep): ")
            desc = prompt("New description (blank to keep): ")
            status = prompt("New status (blank to keep): ")
            priority = prompt("New priority (blank to keep): ")
            due = prompt("New due date (blank to keep): ")
            ok = manager.edit_task(
                tid_i,
                title=title if title != "" else None,
                description=desc if desc != "" else None,
                status=status if status != "" else None,
                priority=priority if priority != "" else None,
                due_date=due if due != "" else None,
            )
            print("Updated." if ok else "Not found.")
        elif choice == "4":
            tid = prompt("Task id: ").strip()
            try:
                tid_i = int(tid)
            except ValueError:
                print("Invalid id.")
                continue
            ok = manager.delete_task(tid_i)
            print("Deleted." if ok else "Not found.")
        elif choice == "5":
            tid = prompt("Task id: ").strip()
            try:
                tid_i = int(tid)
            except Exception:
                print("Invalid id.")
                continue
            print("Done." if manager.mark_completed(tid_i) else "Not found.")
        elif choice == "6":
            tid = prompt("Task id: ").strip()
            try:
                tid_i = int(tid)
            except Exception:
                print("Invalid id.")
                continue
            print("Done." if manager.mark_pending(tid_i) else "Not found.")
        elif choice == "7":
            kw = prompt("Keyword: ")
            res = manager.search_tasks(kw)
            if not res:
                print("No matches.")
            for t in res:
                print(f"[{t.id}] {t.title}")
        elif choice == "8":
            st = prompt("Status: ").strip()
            res = manager.filter_by_status(st)
            for t in res:
                print(f"[{t.id}] {t.title} | {t.status}")
        elif choice == "9":
            order = prompt("Descending? (y/n): ").strip().lower()
            manager.sort_by_due_date(descending=(order == "y"))
            print("Sorted (in memory).")
        elif choice == "10":
            # BUG (intentional): exposed buggy count
            print(f"Count: {manager.count_tasks()}")
        else:
            print("Unknown option.")


if __name__ == "__main__":
    run_cli()
