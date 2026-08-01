"""
Compatibility Test App
-----------------------
A small Flask web app where two people answer the same set of
statements on a 1-5 agreement scale. The app compares their answers
and produces an overall compatibility score plus a per-category
breakdown. Results are saved to a local SQLite database so a
history page can list past tests.

Run locally:
    python app.py
Then open http://127.0.0.1:5000
"""

import os
import sqlite3
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, abort

from questions import CATEGORIES, all_question_ids

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "compatibility.db")


# ---------------------------------------------------------------------------
# Database helpers
# ---------------------------------------------------------------------------

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name_a TEXT NOT NULL,
            name_b TEXT NOT NULL,
            overall_score REAL NOT NULL,
            category_scores TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


# ---------------------------------------------------------------------------
# Scoring logic
# ---------------------------------------------------------------------------

def score_category(answers_a, answers_b, question_ids):
    """
    Given two dicts of {question_id: rating 1-5} and the question ids
    belonging to one category, return a 0-100 similarity score.

    The maximum possible difference on a 1-5 scale is 4, so we scale
    each per-question difference against that to get a 0-100 result.
    """
    diffs = []
    for qid in question_ids:
        a = answers_a.get(qid)
        b = answers_b.get(qid)
        if a is None or b is None:
            continue
        diffs.append(abs(a - b))

    if not diffs:
        return 0.0

    avg_diff = sum(diffs) / len(diffs)
    score = 100 - (avg_diff / 4) * 100
    return round(score, 1)


def compute_scores(answers_a, answers_b):
    """Return (overall_score, {category_key: score}) for the two answer sets."""
    category_scores = {}
    for cat_key, cat in CATEGORIES.items():
        qids = [f"{cat_key}_{i}" for i in range(len(cat["questions"]))]
        category_scores[cat_key] = score_category(answers_a, answers_b, qids)

    overall = round(sum(category_scores.values()) / len(category_scores), 1)
    return overall, category_scores


def parse_answers(form, suffix):
    """
    Pull answers for one person out of the submitted form.
    Fields are named like 'lifestyle_0_a' or 'lifestyle_0_b'.
    """
    answers = {}
    for qid in all_question_ids():
        field_name = f"{qid}_{suffix}"
        value = form.get(field_name)
        if value is not None:
            answers[qid] = int(value)
    return answers


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    return "It works on Render"
   # return render_template("index.html")


@app.route("/quiz")
def quiz():
    return render_template("quiz.html", categories=CATEGORIES)


@app.route("/submit", methods=["POST"])
def submit():
    name_a = request.form.get("name_a", "Person A").strip() or "Person A"
    name_b = request.form.get("name_b", "Person B").strip() or "Person B"

    answers_a = parse_answers(request.form, "a")
    answers_b = parse_answers(request.form, "b")

    total_questions = len(all_question_ids())
    if len(answers_a) < total_questions or len(answers_b) < total_questions:
        # Someone skipped a question - send them back to try again.
        return render_template(
            "quiz.html",
            categories=CATEGORIES,
            error="Please answer every statement for both people before submitting.",
            name_a=name_a,
            name_b=name_b,
        )

    overall, category_scores = compute_scores(answers_a, answers_b)

    conn = get_db()
    cur = conn.execute(
        "INSERT INTO results (name_a, name_b, overall_score, category_scores, created_at) "
        "VALUES (?, ?, ?, ?, ?)",
        (
            name_a,
            name_b,
            overall,
            ",".join(f"{k}:{v}" for k, v in category_scores.items()),
            datetime.utcnow().isoformat(),
        ),
    )
    conn.commit()
    result_id = cur.lastrowid
    conn.close()

    return redirect(url_for("results", result_id=result_id))


@app.route("/results/<int:result_id>")
def results(result_id):
    conn = get_db()
    row = conn.execute("SELECT * FROM results WHERE id = ?", (result_id,)).fetchone()
    conn.close()

    if row is None:
        abort(404)

    category_scores = {}
    for pair in row["category_scores"].split(","):
        key, value = pair.split(":")
        category_scores[key] = float(value)

    breakdown = [
        {"label": CATEGORIES[key]["label"], "score": score}
        for key, score in category_scores.items()
    ]

    return render_template(
        "results.html",
        name_a=row["name_a"],
        name_b=row["name_b"],
        overall=row["overall_score"],
        breakdown=breakdown,
    )


@app.route("/history")
def history():
    conn = get_db()
    rows = conn.execute(
        "SELECT * FROM results ORDER BY created_at DESC LIMIT 50"
    ).fetchall()
    conn.close()
    return render_template("history.html", results=rows)


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


# Make sure the table exists both for local `python app.py` runs and for
# production servers (e.g. gunicorn) that import this module directly.
#init_db()

if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(debug=debug_mode)
