from functools import wraps

from flask import Flask, flash, redirect, render_template, request, session
from werkzeug.security import generate_password_hash, check_password_hash
from cs50 import SQL

app = Flask(__name__)

db = SQL("sqlite:///noteapp.db")
secret_key = "supersecretkeythatnooneisgoingtoguess"
app.config["SECRET_KEY"] = secret_key

def login_required(f):
    """
    Decorate routes to require login.

    https://flask.palletsprojects.com/en/latest/patterns/viewdecorators/
    """

    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/welcome")
        return f(*args, **kwargs)

    return decorated_function


@app.route('/')
@login_required
def home():
    return render_template('index.html')

@app.route('/welcome')
def welcome():
    return render_template('welcome-page.html')

@app.route('/register', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            flash("Missing username or password")
            return redirect("/register")

        hash_pw = generate_password_hash(password)

        try:
            db.execute(
                "INSERT INTO users (username, hash) VALUES (?, ?)",
                username, hash_pw
            )
        except:
            flash("Username already exists")
            return redirect("/register")

        return redirect("/login")

    return render_template('register.html')

@app.route('/login', methods=["GET", "POST"])
def login():
    session.clear()

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = db.execute(
            "SELECT * FROM users WHERE username = ?",
            username
        )

        if len(user) != 1 or not check_password_hash(user[0]["hash"], password):
            flash("Invalid username or password")
            return redirect("/login")

        session["user_id"] = user[0]["id"]
        return redirect("/")

    return render_template('login.html')

@app.route('/create', methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")

        if not content:
            flash("Note cannot be empty")
            return redirect("/create")

        db.execute(
            "INSERT INTO notes (user_id, title, content) VALUES (?, ?, ?)",
            session["user_id"], title, content
        )

        return redirect("/notes")

    return render_template('create-note.html')

@app.route('/trash')
@login_required
def trash():
    notes = db.execute(
        "SELECT * FROM notes WHERE user_id = ? AND deleted = 1 ORDER BY id DESC",
        session["user_id"]
    )

    return render_template('trash.html', notes=notes)

@app.route('/logout')
def logout():
    session.clear()
    return redirect("/login")

@app.route('/notes')
@login_required
def notes():
    notes = db.execute(
        "SELECT * FROM notes WHERE user_id = ? AND deleted = 0 ORDER BY id DESC",
        session["user_id"]
    )

    return render_template('notes.html', notes=notes)

@app.route('/edit/<int:note_id>', methods=["GET", "POST"])
@login_required
def edit(note_id):
    note = db.execute(
        "SELECT * FROM notes WHERE id = ? AND user_id = ?",
        note_id, session["user_id"]
    )

    if len(note) != 1:
        flash("Note not found")
        return redirect("/notes")

    if request.method == "POST":
        title = request.form.get("title")
        content = request.form.get("content")

        db.execute(
            "UPDATE notes SET title = ?, content = ? WHERE id = ? AND user_id = ?",
            title, content, note_id, session["user_id"]
        )

        return redirect(f"/note/{note_id}")

    return render_template("edit-note.html", note=note[0])

@app.route('/delete/<int:note_id>', methods=["POST"])
@login_required
def delete(note_id):
    db.execute(
        "UPDATE notes SET deleted = 1 WHERE id = ? AND user_id = ?",
        note_id, session["user_id"]
    )

    flash("Note moved to trash")
    return redirect("/notes")

@app.route('/restore/<int:note_id>', methods=["POST"])
@login_required
def restore(note_id):
    db.execute(
        "UPDATE notes SET deleted = 0 WHERE id = ? AND user_id = ?",
        note_id, session["user_id"]
    )

    return redirect("/trash")


@app.route('/delete-permanent/<int:note_id>', methods=["POST"])
@login_required
def delete_permanent(note_id):
    db.execute(
        "DELETE FROM notes WHERE id = ? AND user_id = ?",
        note_id, session["user_id"]
    )

    return redirect("/trash")
