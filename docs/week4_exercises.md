# Week 4 Exercises – Branches, Merging, and Conflict Resolution

## Learning goals
Practice:
- `git branch`
- `git switch main` (or `git switch master` depending on your repo)
- `git switch -c feature/task-validation`
- `git merge`
- `git branch -d`

Also practice **manually creating and resolving a merge conflict** without destroying project history.

## Setup
- Commit all current work on your main branch (e.g., `main`) before starting.

## Part A: Feature branch workflow
1. List branches:
   ```bash
   git branch
   ```
2. Create and switch to a feature branch:
   ```bash
   git switch -c feature/task-validation
   ```
3. Make a small, focused change (example): add a helper comment in `task_manager.py` above `validate_task_fields` describing intended validation rules (do not fully fix bugs unless told).
4. Commit:
   ```bash
   git add task_manager.py
   git commit -m "Docs: note intended validation rules"
   ```
5. Switch back to main:
   ```bash
   git switch main
   ```
6. Merge the feature branch:
   ```bash
   git merge feature/task-validation
   ```
7. Delete the merged branch:
   ```bash
   git branch -d feature/task-validation
   ```

## Part B: Create a merge conflict (intentional exercise)
**Goal:** Produce a conflict and resolve it manually.

1. Ensure you are on `main` and working tree clean.
2. Create branch `feature/a-edit` and switch to it:
   ```bash
   git switch -c feature/a-edit
   ```
3. Edit `README.md`: change the first line of the `## Features` section text to: `- Add, edit, delete tasks (A-edit branch)`.
4. Commit:
   ```bash
   git add README.md
   git commit -m "README: change features line on A"
   ```
5. Switch to `main`:
   ```bash
   git switch main
   ```
6. Edit the **same** line in `README.md` to: `- Add, edit, delete tasks (main branch edit)`.
7. Commit on `main`:
   ```bash
   git add README.md
   git commit -m "README: change features line on main"
   ```
8. Merge `feature/a-edit` into `main`:
   ```bash
   git merge feature/a-edit
   ```
9. Git will report a conflict. Open `README.md`, resolve conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) to a final correct sentence you choose, then:
   ```bash
   git add README.md
   git commit -m "Merge feature/a-edit: resolve README conflict"
   ```
10. Verify history:
    ```bash
    git log --oneline --graph -5
    ```

## Rules
- Do **not** delete or overwrite the original project history.
- Do **not** use force push in this course exercise.
- If you get stuck, use `git status` to see what Git expects next.

## Deliverable
- A short note: what conflict occurred, how you resolved it, and the final merged line/text.
