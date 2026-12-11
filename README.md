# MiniTask - Task Management Web Application (Educational Project)

## Project Description
MiniTask is a beginner-friendly Python task management system with a modern web dashboard and a Flask REST API. The web frontend talks to the existing Python `TaskManager` through Flask, and all tasks are stored in the existing JSON storage file (`tasks.json`).

The project is used in a **Software Maintenance and Evolution** course to practice maintenance types, Git workflows, branching/merging/conflicts, API integration, and PyTest. The backend intentionally contains bugs so students can find, document, fix, and test changes.

The original command-line interface (`minitask.py`) is still available. The previous Tkinter desktop GUI has been removed; the current graphical interface is the responsive web application in `frontend/`.

## Features
- Modern responsive task dashboard (desktop, tablet, mobile)
- Sidebar navigation for all, completed, and pending tasks
- Total, completed, and pending task counters
- Task list with status, priority, due date, and description
- Add, edit, delete, complete, and re-open tasks
- Search by title through the existing backend search method
- Task details modal
- Delete confirmation and blank-title warning dialogs
- Success and error toast notifications
- Empty-state and loading states
- JSON persistence through the existing `storage.py` helpers
- Original CLI remains functional
- API integration tests with PyTest

## Technologies Used
- **Backend:** Python 3, Flask
- **Frontend:** HTML5, CSS3, vanilla JavaScript
- **Icons:** Lucide, vendored locally in `frontend/js/lucide.min.js`
- **Font:** System UI stack (Segoe UI on Windows, with Inter as an optional first choice)
- **Storage:** Existing JSON file storage (`storage.py`)
- **Tests:** PyTest

No React, Vite, or other frontend framework is used.

## Task Fields
Each task contains:
- `id` (integer)
- `title` (string)
- `description` (string)
- `status` (string, e.g. `pending`, `completed`)
- `priority` (string, e.g. `low`, `medium`, `high`)
- `creation_date` (ISO date string)
- `due_date` (ISO date string or `null`)

## Project Structure
```
MiniTask/
├── app.py                 # Flask web server + REST API
├── frontend/
│   ├── index.html         # Dashboard markup
│   ├── css/
│   │   └── style.css      # Responsive dashboard styles
│   └── js/
│       ├── app.js         # API calls and UI behavior
│       └── lucide.min.js  # Vendored Lucide icon library
├── minitask.py            # Original CLI entry point
├── task_manager.py        # Task model + TaskManager logic (contains intentional bugs)
├── storage.py             # JSON load/save helpers
├── test_minitask.py       # Original PyTest tests (some intentionally fail)
├── test_api.py            # Flask API integration tests
├── requirements.txt
├── README.md
├── .gitignore
├── tasks.json             # Created automatically when tasks are saved
└── docs/
    ├── maintenance_issues.md
    ├── week1_exercises.md
    ├── week2_exercises.md
    ├── week3_exercises.md
    ├── week4_exercises.md
    ├── week5_exercises.md
    └── week6_exercises.md
```

## Requirements
- Python 3.10+ (tested on Windows with Python 3.14)
- Flask 3+
- PyTest (for tests)
- No internet connection is required to use the dashboard; fonts fall back to the system UI font and Lucide icons are bundled locally.

## Installation (Windows PowerShell)
The project already includes a virtual environment at `D:\All\COLLEGE\maintanance\Project\venv`.

```powershell
cd D:\All\COLLEGE\maintanance\Project
.\venv\Scripts\Activate.ps1
pip install -r MiniTask\requirements.txt
```

If PowerShell blocks activation, allow it for the current terminal session only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

If you prefer to create a new virtual environment inside `MiniTask`:

```powershell
cd D:\All\COLLEGE\maintanance\Project\MiniTask
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## How to Run the Backend and Web App
From the `MiniTask/` folder with the virtual environment active:

```powershell
python app.py
```

Flask starts on port 5000:

```
http://127.0.0.1:5000
```

Keep the terminal running while using the dashboard. Stop the server with `Ctrl+C`.

The Flask server serves both the API and the frontend files. Tasks are loaded from `tasks.json` in the working directory at startup and saved after every add, edit, delete, complete, or pending operation.

### Optional: Use a Different Storage File
Set the `MINITASK_STORAGE_FILE` environment variable before starting the server:

```powershell
$env:MINITASK_STORAGE_FILE = "C:\path\to\my-tasks.json"
python app.py
```

## How to Use the Dashboard
- **Dashboard / counters:** Displays total, completed, and pending tasks reported by the backend.
- **Sidebar:** Switch between all tasks, completed tasks, and pending tasks.
- **Search:** Type in the search bar to search titles through `GET /api/tasks/search`.
- **Add Task:** Opens the task form with title, description, status, priority, and optional due date.
- **Edit Task:** Use the pencil icon on a task row.
- **View Details:** Use the eye icon to see the full backend task record.
- **Complete / Pending:** Click the circular status button on a task row.
- **Delete Task:** Use the trash icon and confirm in the dialog.
- **Blank titles:** The form warns that the backend accepts blank titles (an intentional bug) and asks whether to continue.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Serves the web dashboard |
| GET | `/api/tasks` | List all tasks. Optional `?status=pending` or `?status=completed` filter |
| GET | `/api/tasks/count` | Task count from `count_tasks()` (intentionally buggy) |
| GET | `/api/tasks/stats` | Total, completed, and pending counts from the backend |
| GET | `/api/tasks/search?q=keyword` | Search titles using `search_tasks()` |
| GET | `/api/tasks/<id>` | Get one task or `404` |
| POST | `/api/tasks` | Add a task and return `201` |
| PUT | `/api/tasks/<id>` | Edit one or more task fields |
| DELETE | `/api/tasks/<id>` | Delete a task |
| POST | `/api/tasks/<id>/complete` | Mark a task completed |
| POST | `/api/tasks/<id>/pending` | Mark a task pending |

Example `POST /api/tasks` body:

```json
{
  "title": "Write report",
  "description": "Q4 summary",
  "status": "pending",
  "priority": "high",
  "due_date": "2026-12-31"
}
```

The API returns JSON errors with appropriate status codes (`400`, `404`, `405`, `500`) for invalid requests and failures.

## How to Run Tests
From the `MiniTask/` folder with the virtual environment active:

```powershell
python -m pytest -q
```

Current expected results on the intentionally buggy version:

- `test_minitask.py`: **3 failed, 3 passed** — the three failures are the intentional maintenance bugs.
- `test_api.py`: **5 passed** — Flask API integration tests.

Run only the original tests:

```powershell
python -m pytest test_minitask.py -q
```

Run only the API tests:

```powershell
python -m pytest test_api.py -q
```

Do not change the original tests just to make them pass.

## Intentional Maintenance Bugs (Preserved)
The following backend bugs are intentionally preserved and must not be fixed until the course instructions say so:

1. **`count_tasks()` returns an incorrect count.** It returns `len(tasks) - 1` when tasks exist. The dashboard Total card and `GET /api/tasks/count` expose this behavior.
2. **Empty titles are accepted.** `POST /api/tasks` with `"title": ""` returns `201` and stores the task.
3. **Spaces-only titles are accepted.** `POST /api/tasks` with `"title": "   "` returns `201` and stores the task.

The web frontend does not hide these bugs:
- The Total counter uses the backend count endpoint.
- Blank titles are displayed as `(empty title)` or `(spaces-only title)` and highlighted in amber.
- The add/edit form warns about blank titles but still allows them after confirmation.

Other known backend quirks also remain, including title-only search, broad exception handling, and limitations in `edit_task()` and `delete_task()`.

## Known Limitations (Intentional / Educational)
- The Total counter may not match the visible number of task rows because of the `count_tasks()` bug.
- Empty and spaces-only titles are accepted by the backend.
- Search uses `search_tasks()`, which is title-only and does not search descriptions.
- `edit_task()` cannot clear an existing due date: leaving the due-date field blank keeps the current value. The dashboard reports this after saving.
- Invalid status or priority values can still be sent directly to the API, although the web form uses dropdowns.
- `delete_task()` has known edge-case behavior in the backend.
- The dashboard works offline; system fonts and bundled Lucide icons are used.

## How to Run the Original CLI
From the `MiniTask/` folder:

```powershell
python minitask.py
```

Tasks are saved to `tasks.json` when the CLI exits with option `0`.

## Notes for Students
- Do **not** fix bugs until your exercise instructions tell you to.
- Keep a copy of this original buggy state for comparison using Git commits or branches.
- Read `docs/maintenance_issues.md` and the weekly exercises for the intended maintenance workflow.
