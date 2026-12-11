# Week 2 Exercises – Git Foundations and Repository Setup

## Learning goals
Practice basic Git commands from the course:
- `git init`
- `git status`
- `git add .`
- `git commit -m "Initial commit"`
- `git log --oneline`

## Preparation
1. Open a terminal in the `MiniTask` folder (the folder that contains `minitask.py`).
2. Ensure you have Git installed: `git --version`

## Steps (do in order)
1. **Initialize a repository**
   ```bash
   git init
   ```

2. **Check status**
   ```bash
   git status
   ```
   Record what files are untracked.

3. **Stage all files**
   ```bash
   git add .
   ```

4. **Verify staged state**
   ```bash
   git status
   ```

5. **Create the initial commit**
   ```bash
   git commit -m "Initial commit"
   ```

6. **View history**
   ```bash
   git log --oneline
   ```

## Exercises
- **E2.1:** Take screenshots or copy terminal output for each command above into a lab note.
- **E2.2:** Create a file named `NOTES.md` with one sentence about the project, then run `git status`, `git add NOTES.md`, `git commit -m "Add notes file"`, and show `git log --oneline`.
- **E2.3:** Intentionally create a temporary file (e.g., `temp_ignore_me.txt`), run `git status`, then delete it and confirm `git status` again.

## Notes
- Do not commit real secrets. `tasks.json` is listed in `.gitignore`.
- If your default branch name differs, that is fine for this course exercise unless instructed otherwise.
