# INSTRUCTOR-ONLY REPORT (DO NOT SHARE WITH STUDENTS UNTIL AFTER PRACTICE)

This file lists intentionally introduced bugs in the MiniTask buggy version. Use it for grading/verification only.

## Bug IDs and symptoms (intentional)

### BUG-01 (task_manager.add_task / validation)
- **Location:** `task_manager.py` — `TaskManager.add_task`, `validate_task_fields`
- **Symptom:** Empty titles (`""`) and whitespace-only titles (e.g., spaces/tabs/newlines in practice depending on checks) are accepted.
- **Intended fix direction:** Validate title is not None/empty/whitespace-only; reject with exception or clear return policy (project states tests may expect `ValueError` in some cases).

### BUG-02 (task_manager.count_tasks)
- **Location:** `task_manager.py` — `count_tasks`
- **Symptom:** Returns `len(tasks) - 1` when list non-empty (off-by-one). Example: 2 tasks => returns 1.
- **Intended fix direction:** Return `len(self.tasks)`.

### BUG-03 (task_manager.delete_task)
- **Location:** `task_manager.py` — `delete_task`
- **Symptom:** Deletion logic is fragile; in certain manipulations can remove wrong index/item (implementation does `del self.tasks[i]` after find but logic is error-prone in some scenarios). Also pattern can be unsafe if list modified unexpectedly.
- **Intended fix direction:** Remove by matching `id` safely (e.g., iterate copy or build new list / use `pop` carefully) and ensure only matching task removed.

### BUG-04 (task_manager.search_tasks)
- **Location:** `task_manager.py` — `search_tasks`
- **Symptom:** Only searches in `title` (`kw in t.title`). Does not search in `description`. Also simple substring search can miss expected behavior for some cases; no normalization for case in a consistent way documented—students may expect case-insensitive search depending on requirements they infer. Also `keyword is None` returns empty list (possibly surprising) but main symptom: incomplete results (misses description matches).
- **Intended fix direction:** Define and implement search rules (e.g., title OR description, case-insensitive) consistently.

### BUG-05 (task_manager.sort_by_due_date)
- **Location:** `task_manager.py` — `sort_by_due_date`
- **Symptom:** Uses string sort with `None` mapped to `"9999-12-31"` pushing all None to end in ascending by key but behavior can be confusing; also exceptions are swallowed. Sorting results can be incorrect for malformed dates or unexpected values.
- **Intended fix direction:** Parse dates carefully, define None ordering explicitly, do not swallow exceptions silently.

### BUG-06 (duplicates allowed)
- **Location:** `task_manager.py` — `add_task` (and no duplicate prevention)
- **Symptom:** Duplicate tasks (same title, etc.) are allowed silently.
- **Intended fix direction:** Define policy (reject or allow) and enforce consistently; `find_duplicates_by_title` is naive.

### BUG-07 (invalid inputs accepted)
- **Location:** `task_manager.py` — `add_task`, `edit_task`, `validate_task_fields`
- **Symptom:** Invalid `status`/`priority` values not validated; `validate_task_fields` incomplete (does not reject whitespace-only).
- **Intended fix direction:** Add validation (allowed sets) and use it on add/edit.

### BUG-08 (empty list edge behaviors)
- **Location:** Various methods
- **Symptom:** `count_tasks()` returns `0` when empty is okay by implementation? Wait: implementation returns `0` if empty else `len-1` so empty gives 0 (accidentally?) but non-empty wrong. Also other methods may behave oddly; e.g. `sort_by_due_date` on empty is fine. Main issue called out: count wrong when non-empty; edge cases documented in issues.
- **Intended fix direction:** Ensure predictable behavior for empty lists across operations.

### BUG-09 (broad exception handling / silent failures)
- **Location:** `task_manager.py` — `sort_by_due_date` catches Exception and passes; `storage.py` catches Exception broadly and returns empty manager or skips entries.
- **Symptom:** Errors hidden, hard to debug.
- **Intended fix direction:** Catch specific exceptions, log or re-raise appropriately for course level.

### BUG-10 (regression risk in edit/add interactions)
- **Location:** `task_manager.py` — `edit_task` allows bad values; `add_task` no validation; changing behavior in one place can break assumptions (e.g., filters rely on exact strings).
- **Symptom:** Inconsistent states possible (e.g., status not in expected set) causing filter confusion.
- **Intended fix direction:** Centralize validation, normalize inputs.

### BUG-11 (special characters search)
- **Location:** `task_manager.py` — `search_tasks` uses simple `in` on title only; behavior may be surprising but primarily incomplete results vs description; special chars themselves are strings—main issue is “search returns incomplete results” and “special characters…” mentioned in issues list. Combined with title-only search.
- **Intended fix direction:** Improve search logic and define behavior clearly.

## Notes
- These are intentional for Software Maintenance & Evolution exercises (Weeks 1–6).
- Students should discover via tests, debugging, and issue report `docs/maintenance_issues.md`.
