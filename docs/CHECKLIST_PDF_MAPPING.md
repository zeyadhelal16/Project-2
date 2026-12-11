# Checklist: Project Exercises Mapped to Course Weeks/Topics (from PDFs)

This checklist maps MiniTask exercises/docs to the topics found in the provided lecture PDFs (MaintenanceLec 1–8, as extracted into `Project/_pdf_extract/lec*.txt`).

## Week 1 (PDF context: Lec1 + Lec2 themes)
**PDF topics (from extracts):** Software evolution stages (Lec1: Initial development, Evolution, Servicing, Phaseout), maintenance types/intention-based classification (Lec2: corrective, adaptive, perfective, preventive), activity/evidence perspectives, maintenance concepts overview.

**Project mapping:**
- `docs/week1_exercises.md`: classify MI-001–MI-012 into corrective/adaptive/perfective/preventive; corrective write-up; adaptive change request; perfective proposal; preventive refactor ideas; regression planning discussion.
- `docs/maintenance_issues.md`: symptom/expected/actual/severity used to practice maintenance reasoning.

## Week 2 (PDF context: Git/tooling practice mentioned in course plan; Lec PDFs focus on maintenance/evolution/reengineering topics)
**PDF topics:** Course lab workflow (Git basics as listed in your prompt) — align with Lec2–4 process thinking? The user specified Week 2 tasks explicitly (`git init`, `status`, `add`, `commit`, `log`).

**Project mapping:**
- `docs/week2_exercises.md`: full step-by-step Git init + initial commit workflow on MiniTask.
- Repo files ready: `README.md`, `.gitignore`, source + tests + docs.

## Week 3 (PDF context: daily Git workflow)
**PDF topics:** User-listed Week 3 commands/history inspection.

**Project mapping:**
- `docs/week3_exercises.md`: scenarios for `diff`, `diff --staged`, `restore`, `show`, `revert` using MiniTask edits.

## Week 4 (PDF context: branching/merging/conflicts)
**PDF topics:** User-listed Week 4 commands and conflict exercise.

**Project mapping:**
- `docs/week4_exercises.md`: feature branch, merge, manual conflict on `README.md`, resolution steps, history check.

## Week 5 (PDF context: PyTest fundamentals)
**PDF topics:** Testing mindset aligns with maintenance (regression testing mentioned in Lec context such as impact analysis/testing references in later lectures). User specifies Week 5 PyTest basics.

**Project mapping:**
- `docs/week5_exercises.md`: run `pytest`, interpret failures, map to issues, add a test idea.
- `test_minitask.py`: initial tests including some that fail due to intentional bugs (empty title raises expected in test but code currently allows — demonstrates failing test).

## Week 6 (PDF context: assertions, edge cases, parametrization, fixtures)
**PDF topics:** Quality assurance/testing emphasis appears across lectures (e.g., verification/validation mentions in reengineering/change mini-cycle in Lec4 extracts; testing practice is the lab focus here).

**Project mapping:**
- `docs/week6_exercises.md`: edge/exception/normal scenarios, `pytest.raises`, `parametrize`, `fixtures`, minimum 8 scenarios guidance.
- `test_minitask.py`: includes examples using `pytest.raises`, normal asserts; students extend with parametrize/fixtures.

## Cross-cutting (Lec4–6 extracts referenced implicitly)
- **Reengineering/reverse engineering concepts (Lec5–6):** useful when students analyze buggy code structure (`task_manager.py`, `storage.py`) before refactoring.
- **Change Mini-Cycle (Lec4):** aligns with “document issue → analyze → implement change → verify → update docs” in maintenance exercises.

## Quick verification checklist (for you)
- [ ] `MiniTask/minitask.py` runs (menu) even with bugs.
- [ ] `MiniTask/test_minitask.py` runs with `pytest` and shows some failures (by design).
- [ ] `docs/maintenance_issues.md` lists MI-001–MI-012 with no solutions.
- [ ] `docs/INSTRUCTOR_ONLY_BUGS.md` exists and is separate (do not share with students early).
- [ ] All `docs/week1_exercises.md` through `docs/week6_exercises.md` present.
