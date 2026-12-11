# Week 5 Exercises – PyTest Fundamentals

## Learning goals
- Run PyTest on `test_minitask.py`.
- Understand that some tests may **fail** because of intentional bugs in the implementation.
- Practice reading failures and mapping them to `docs/maintenance_issues.md`.

## Setup
```bash
pip install -r requirements.txt
pytest -v
```

## What to observe
- Tests related to **invalid/empty titles** may fail or behave unexpectedly depending on current buggy behavior.
- Tests related to **counting** may fail.
- Tests related to **removing/deleting** may fail in edge cases.
- Some tests assert **expected exceptions**; if the code does not raise them yet, tests will fail—that is intentional for learning.

## Exercises
1. **Run all tests**
   ```bash
   pytest -v
   ```
   Record which tests passed and which failed.

2. **Map failures to issues**
   For each failing test, write down:
   - Test name
   - Observed failure message (short)
   - Likely related issue ID(s) from `docs/maintenance_issues.md`

3. **Add a new test (student task)**
   Add a test function in `test_minitask.py` that checks searching with a keyword that appears in the **description** (if you believe it should match). Run `pytest -v` and record whether it fails and why.

4. **Do not “fix” the app to pass tests yet**
   Unless your instructor says otherwise, keep implementation as-is and treat failures as evidence of bugs/missing behavior.

## Suggested commands
```bash
pytest test_minitask.py -v
pytest -k add -v
pytest -k count -v
```
