# Maintenance Issue Report (MiniTask)

This document lists reported symptoms observed in the MiniTask application. It is intended for maintenance practice. **Do not include fixes here**; record investigation notes separately.

## Issue ID: MI-001
- **Reported symptom:** Users can add a task with an empty title and the task appears in the list.
- **Expected behavior:** The system should reject tasks with an empty title and show/return a validation error.
- **Actual behavior:** A task is created and stored even when the title is empty.
- **Severity:** High
- **Suggested verification method:** Add a task with `title=""` via CLI or `TaskManager.add_task("")` and list tasks; observe whether an empty-titled task exists.

## Issue ID: MI-002
- **Reported symptom:** Users can add a task whose title contains only spaces (e.g., `"   "`).
- **Expected behavior:** Titles made only of whitespace should be rejected as invalid.
- **Actual behavior:** A task is created with a whitespace-only title.
- **Severity:** High
- **Suggested verification method:** Add a task with a spaces-only title and verify it appears in the task list.

## Issue ID: MI-003
- **Reported symptom:** `count_tasks()` reports the wrong number of tasks in the list.
- **Expected behavior:** The count should equal the number of tasks currently stored.
- **Actual behavior:** The reported count is different from the actual number of tasks (observed in normal use).
- **Severity:** Medium
- **Suggested verification method:** Add N tasks and compare `count_tasks()` result to the actual list length.

## Issue ID: MI-004
- **Reported symptom:** Deleting a task sometimes removes the wrong task.
- **Expected behavior:** Deleting by task ID removes only the task with that ID.
- **Actual behavior:** In some situations the wrong task is removed from the list.
- **Severity:** High
- **Suggested verification method:** Create multiple tasks, delete a specific ID, then list tasks and verify which items remain.

## Issue ID: MI-005
- **Reported symptom:** Searching for a keyword does not return all matching tasks.
- **Expected behavior:** Search should find tasks that match the keyword according to the defined search rules (e.g., in title/description as specified by requirements).
- **Actual behavior:** Some matching tasks are missing from search results.
- **Severity:** Medium
- **Suggested verification method:** Create tasks with keywords in title and/or description; search and compare to manual inspection.

## Issue ID: MI-006
- **Reported symptom:** Sorting tasks by due date produces incorrect order.
- **Expected behavior:** Tasks should be ordered by due date correctly (ascending/descending as requested), with a clear rule for missing due dates.
- **Actual behavior:** Order appears wrong in some cases (including tasks with or without due dates).
- **Severity:** Medium
- **Suggested verification method:** Create tasks with various due dates (and some `None`) and sort ascending/descending; verify order manually.

## Issue ID: MI-007
- **Reported symptom:** Duplicate tasks can exist and cause confusion in the system.
- **Expected behavior:** The system should handle duplicate tasks in a defined way (prevent duplicates or clearly manage them) consistent with requirements.
- **Actual behavior:** Duplicate-like tasks (e.g., same title) can be added/observed without proper handling.
- **Severity:** Medium
- **Suggested verification method:** Add two tasks with the same title/fields and inspect list/count/search behavior.

## Issue ID: MI-008
- **Reported symptom:** Invalid inputs are sometimes accepted or cause unexpected behavior.
- **Expected behavior:** Invalid status/priority or invalid date formats should be validated with clear feedback.
- **Actual behavior:** Some invalid inputs are accepted or processed incorrectly.
- **Severity:** Medium
- **Suggested verification method:** Try invalid status values, invalid priority values, or malformed due dates and observe results.

## Issue ID: MI-009
- **Reported symptom:** Operations on an empty task list behave incorrectly in some cases.
- **Expected behavior:** Counting, listing, searching, filtering, sorting, and deleting on an empty list should behave predictably and safely.
- **Actual behavior:** Some operations return surprising results when no tasks exist.
- **Severity:** Low
- **Suggested verification method:** Start from an empty manager/list and call count, search, filter, sort, delete by missing ID.

## Issue ID: MI-010
- **Reported symptom:** Some errors are swallowed or handled poorly, making debugging difficult.
- **Expected behavior:** Errors should be handled clearly; unexpected exceptions should not be silently ignored during normal operations.
- **Actual behavior:** Certain failures are hidden by broad exception handling.
- **Severity:** Medium
- **Suggested verification method:** Trigger edge cases (bad data, unexpected types) and observe whether failures are silent or reported.

## Issue ID: MI-011
- **Reported symptom:** A change in one function causes unexpected behavior in another feature (regression-like symptom).
- **Expected behavior:** Independent features should remain stable when another feature is modified.
- **Actual behavior:** Editing or updating task fields in some cases leads to unexpected results elsewhere (e.g., status/priority inconsistencies affecting filters).
- **Severity:** Medium
- **Suggested verification method:** Add tasks, edit fields, then run filter/search/count and compare to expectations.

## Issue ID: MI-012
- **Reported symptom:** Tasks containing special characters in the title are not handled correctly in some operations.
- **Expected behavior:** Titles with special characters (e.g., symbols, punctuation) should be stored and searchable consistently.
- **Actual behavior:** Search or display/behavior may be incomplete or incorrect for special-character titles.
- **Severity:** Low
- **Suggested verification method:** Add tasks with titles containing characters like `@`, `#`, `!`, `:`, quotes, and test search/list behavior.
