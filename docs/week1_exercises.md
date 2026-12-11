# Week 1 Exercises – Software Maintenance and Evolution

Use the MiniTask project (buggy version) and the lecture material (MaintenanceLec 1–4 context) to practice classification and reasoning.

## Learning goals
- Distinguish **Corrective**, **Adaptive**, **Perfective**, and **Preventive** maintenance.
- Identify **regression** risks when making changes.
- Practice writing clear issue observations (symptoms vs causes).

## Tasks
1. **Classify issues (Corrective / Adaptive / Perfective / Preventive)**
   - Open `docs/maintenance_issues.md`.
   - For each issue ID (MI-001 to MI-012), assign the most appropriate maintenance type and justify in 2–3 sentences in your own notes (separate file or notebook).
   - Example prompt: “MI-003 gives wrong counts—what type is fixing this if it is a logic defect?” 

2. **Corrective maintenance example**
   - Pick one defect-like symptom (e.g., wrong count or wrong delete behavior).
   - Document: symptom, steps to reproduce, expected vs actual, suspected area in code (`task_manager.py`, `storage.py`, or `minitask.py`).

3. **Adaptive maintenance example**
   - Imagine MiniTask must run with a new rule: due dates must be validated against “today” in a future Python version/environment policy, or the storage format changes to a new JSON schema version field.
   - Write a short change request (no code required) describing what would need to adapt.

4. **Perfective maintenance example**
   - Propose an improvement (e.g., better search that includes description, or better CLI messages) without changing core intended behavior except the enhancement.
   - Describe expected user-visible improvement.

5. **Preventive maintenance example**
   - Identify code areas with broad `except Exception:` or missing validation that could cause future failures.
   - Propose preventive refactors (e.g., input validation helpers, specific exceptions).

6. **Regression scenario**
   - Describe a hypothetical change: “Refactor `delete_task` to use `remove()` by object.”
   - Predict what regression tests you should run (list test cases/scenarios).

## Deliverable for Week 1
- A short report (Markdown or text) with: classifications table, one corrective write-up, one adaptive request, one perfective proposal, one preventive proposal, and one regression plan.
