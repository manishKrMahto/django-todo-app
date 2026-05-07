# Django ToDo Project

A Django-based ToDo app with full CRUD operations — add, edit, delete, and mark tasks as done/undone.

## Tech Stack

- Django 5.x
- Bootstrap 5.3
- Font Awesome 4.7
- SQLite (default database)

## Project Structure

```
ToDo/
├── manage.py
├── db.sqlite3
├── templates/
│   ├── home.html        # Main task dashboard
│   └── edit_task.html   # Edit task form
├── todo_main/           # Project config (settings, root URLs)
└── todo_app/            # App logic (models, views, URLs)
```

## Setup

1. **Clone the repo and navigate into it:**

   ```bash
   git clone https://github.com/manishKrMahto/django-todo-app.git
   cd ToDo
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**

   ```bash
   pip install django
   ```

4. **Apply migrations:**

   ```bash
   python manage.py migrate
   ```

5. **Run the development server:**

   ```bash
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/` in your browser.

## Pages

| Page | URL | Description |
|------|-----|-------------|
| Home | `/` | View all active and completed tasks |
| Edit Task | `/todo_app/edit_task/<id>/` | Edit an existing task |

## URL Reference

| Method | URL | Action |
|--------|-----|--------|
| GET | `/` | Home — list active and completed tasks |
| POST | `/todo_app/addtask/` | Add a new task |
| GET | `/todo_app/mark_as_done/<id>/` | Mark a task as done |
| GET | `/todo_app/mark_as_undone/<id>/` | Mark a task as undone |
| GET/POST | `/todo_app/edit_task/<id>/` | Edit a task |
| GET | `/todo_app/delete_task/<id>/` | Delete a task |

## Data Model

**Task**

| Field | Type | Default |
|-------|------|---------|
| `task` | CharField (max 300) | — |
| `is_completed` | BooleanField | `False` |
| `created_at` | DateTimeField | auto |
| `updated_at` | DateTimeField | auto |

## Features

- **Home dashboard** — active tasks on the left, completed tasks on the right, with today's date shown
- **Add task** — type in the input at the bottom and click Add
- **Mark as Done / Undone** — toggle task completion status
- **Edit task** — update the task text inline
- **Delete task** — permanently remove a task
