# Week 6 Exercises – Assertions, Edge Cases, Parametrization, and Fixtures

## Learning goals
Practice:
- `assert` in tests
- Edge cases and boundary conditions
- `pytest.raises()`
- `pytest.mark.parametrize()`
- `@pytest.fixture`

Some scenarios below are designed so that **initial tests may fail** due to intentional bugs. Do not fix the main application unless instructed.

## Required scenarios (minimum set)
Prepare or extend tests to cover at least **eight** scenarios total:
- **Three normal cases**
- **Three edge cases**
- **Two exception cases**

The provided `test_minitask.py` includes a starting point; you should expand it.

## Scenario ideas
### Normal cases (examples)
1. Add a task with valid title/description/status/priority/due date and verify fields.
2. Count tasks after adding two tasks (be aware of current buggy count behavior when asserting expected values).
3. Mark a task completed and verify status.

### Edge cases (examples)
4. Empty string title (`""`) — document expected vs actual.
5. Title that is only spaces (`"   "`) — document expected vs actual.
6. Duplicate task titles added twice — observe behavior.
7. Operations on an empty `TaskManager` (count/list/search/filter/sort/delete).
8. Title containing special characters (e.g., `@task #1!`) — search/list behavior.

### Exception cases (examples)
Use `pytest.raises(...)` when you decide the correct behavior is to raise (e.g., invalid title). Examples:
- Adding a task with empty title should raise `ValueError` (design choice) — test with `pytest.raises(ValueError)`.
- Adding a task with spaces-only title should raise `ValueError`.

> Note: In the current buggy implementation, these may **not** raise. Writing the test now captures the **expected** behavior for later maintenance/fixing work.

## Using parametrize (example pattern)
```python
import pytest

@pytest.mark.parametrize("bad_title", ["", "   ", "\t\n"])
def test_reject_bad_titles_example(bad_title):
    ...
```

## Using fixtures (example pattern)
```python
import pytest
from task_manager import TaskManager

@pytest.fixture
def manager():
    return TaskManager()

def test_add_one(manager):
    manager.add_task("Test", "desc")
    assert len(manager.list_tasks()) >= 1
```

## Deliverables
- Extended `test_minitask.py` (or additional test file if your instructor allows) demonstrating the eight scenarios.
- A short note listing which of your new tests fail due to intentional bugs vs pass as normal behavior.
