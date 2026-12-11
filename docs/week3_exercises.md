# Week 3 Exercises – Daily Git Workflow and History

## Learning goals
Practice inspecting changes and undoing work safely:
- `git status`
- `git diff`
- `git diff --staged`
- `git log --oneline`
- `git show`
- `git restore`
- `git revert`

## Prerequisites
- Repository already initialized with at least the initial commit (Week 2).
- Work inside the `MiniTask` project folder.

## Scenario A: Modify code and inspect
1. Open `task_manager.py` and change the default `priority` in `add_task` parameter default from `"medium"` to `"low"` (edit only this default for the exercise).
2. Run:
   ```bash
   git status
   git diff
   ```
3. Stage the file:
   ```bash
   git add task_manager.py
   git diff --staged
   ```
4. Unstage it (safe undo of staging):
   ```bash
   git restore --staged task_manager.py
   git status
   ```
5. Discard the working tree change (safe only because you want to throw it away):
   ```bash
   git restore task_manager.py
   git status
   ```

## Scenario B: Commit a small change then inspect
1. Add a comment line at the top of `minitask.py` (e.g., `# week3 practice`) and save.
2. Stage and commit:
   ```bash
   git add minitask.py
   git commit -m "Practice: small edit in CLI"
   ```
3. View history and details:
   ```bash
   git log --oneline
   git show HEAD
   ```

## Scenario C: Revert a commit (safe history-preserving undo)
1. Create another small change (e.g., edit `README.md`: add a blank line at the end), commit it with message `Practice: README tweak`.
2. Run `git log --oneline` and copy the hash of **that commit** (not HEAD if you prefer practice).
3. Revert it:
   ```bash
   git revert <commit_hash>
   ```
4. Confirm with `git log --oneline` and `git show HEAD`.

## Exercises
- **E3.1:** Explain in your own words the difference between `git restore <file>` and `git restore --staged <file>`.
- **E3.2:** Using `git diff` and `git diff --staged`, demonstrate a change that is unstaged vs staged.
- **E3.3:** After a `git revert`, is the original commit removed from history? Answer yes/no and explain briefly.

## Safety notes
- Prefer `git restore` over older reset patterns for beginners in these exercises.
- Do not use `git revert` on commits that others have shared unless you understand the team workflow; for this local course repo it is fine.
