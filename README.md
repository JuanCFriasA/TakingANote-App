# 📝 TakingANote

> A clean, full-stack note-taking web app built with Flask, SQLite, and vanilla CSS.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=flat-square&logo=bootstrap&logoColor=white)

---

## Features

- 🔐 **User authentication** — Register, log in, and log out securely with hashed passwords
- ✏️ **Create & edit notes** — Write and update notes with a title and full content
- 🔍 **Real-time search** — Filter notes instantly by title or content, no page reload
- 🏠 **Dashboard** — See your 5 most recent notes the moment you log in
- 🗑️ **Trash bin** — Soft-delete notes and restore or permanently remove them later
- 🔒 **Private by design** — Every query is scoped to the logged-in user

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python / Flask |
| Database | SQLite via cs50 |
| Auth | Werkzeug password hashing + Flask sessions |
| Frontend | Jinja2, HTML, custom CSS, Bootstrap 5 |

---

## Getting Started

```bash
# Clone the repo
git clone https://github.com/your-username/takinganote.git
cd takinganote

# Install dependencies
pip install flask cs50 werkzeug

# Run the app
flask run
```

Then open `http://127.0.0.1:5000` in your browser.

> **Database:** The app expects a `noteapp.db` SQLite file with `users` and `notes` tables. Create it with:
> ```sql
> CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL, hash TEXT NOT NULL);
> CREATE TABLE notes (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, title TEXT, content TEXT NOT NULL, deleted INTEGER NOT NULL DEFAULT 0);
> ```

---

## Project Structure

```
takinganote/
├── app.py                 # All Flask routes and logic
├── noteapp.db             # SQLite database
├── static/
│   └── styles.css         # Custom design system
└── templates/
    ├── layout.html        # Base template (nav, flash messages)
    ├── welcome-page.html  # Public landing page
    ├── login.html
    ├── register.html
    ├── index.html         # Dashboard with recent notes
    ├── notes.html         # Full notes list + search
    ├── note.html          # Single note view
    ├── create-note.html
    ├── edit-note.html
    └── trash.html
```

---

## Screenshots

> _Add screenshots here_

---

*Built as a final project for [CS50x](https://cs50.harvard.edu/x/).*