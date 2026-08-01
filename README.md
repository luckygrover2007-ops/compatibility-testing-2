# Two Circles — Compatibility Test

A Flask web app where two people rate the same 16 statements
(lifestyle, values, interests, communication) on a 1–5 scale. The app
compares their answers and shows an overall compatibility score plus
a category breakdown. Results are saved to a local SQLite database so
you can browse past tests on the History page.

## Project structure

```
compatibility-app/
├── app.py               # Flask routes, scoring logic, database
├── questions.py         # The question bank, grouped by category
├── requirements.txt     # Python dependencies
├── Procfile             # Tells a host how to start the app (gunicorn)
├── .gitignore
├── static/
│   ├── css/style.css
│   └── js/script.js
└── templates/
    ├── base.html
    ├── index.html
    ├── quiz.html
    ├── results.html
    ├── history.html
    └── 404.html
```

## 1. Run it locally in VS Code

**Requirements:** Python 3.9+ and VS Code with the Python extension installed.

1. Open the `compatibility-app` folder in VS Code (`File > Open Folder`).
2. Open a terminal in VS Code (`` Ctrl+` ``) and create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate it:
   - **Windows:** `venv\Scripts\activate`
   - **Mac/Linux:** `source venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the app:
   ```bash
   python app.py
   ```
6. Open **http://127.0.0.1:5000** in your browser.

The first run automatically creates `compatibility.db` (a local SQLite
file) to store results. It's git-ignored, so it won't be uploaded.

## 2. Upload to GitHub

You're right that you'll need to push this to GitHub first. From the
`compatibility-app` folder in the VS Code terminal:

```bash
git init
git add .
git commit -m "Initial commit: compatibility test app"
```

Then create a new, empty repository on GitHub (no README/license —
you already have one), and connect it:

```bash
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git
git push -u origin main
```

(You can also do all of this through VS Code's built-in **Source
Control** panel instead of the terminal — click the branch icon in the
bottom-left corner, or use `Publish to GitHub` from the Source Control
tab.)

## 3. Deploying it

One important thing for your internship writeup: **GitHub itself only
hosts static files** (via GitHub Pages) — it can't run a Python/Flask
backend. So "deploy on GitHub" really means two separate steps: your
*code* lives on GitHub, and a separate free host actually *runs* it.
Two solid, free options that both connect directly to a GitHub repo:

### Option A: Render (recommended, straightforward for Flask)
1. Sign up at [render.com](https://render.com) and connect your GitHub account.
2. Click **New > Web Service** and select your repository.
3. Settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
4. Click **Create Web Service**. Render builds and deploys automatically,
   and redeploys every time you push to `main`.

### Option B: PythonAnywhere
Good if you want something very simple with no build/start commands to
configure — you upload/clone your code and set the WSGI file to point
at `app.app`. Their [Flask quickstart](https://help.pythonanywhere.com/pages/Flask/)
walks through it.

### Option C: Railway
Similar flow to Render — connect the GitHub repo, it detects the
`Procfile` and deploys automatically.

Whichever you pick, the `Procfile` (`web: gunicorn app:app`) is already
set up for it.

## Notes for your writeup

- **Scoring:** For each statement, we take the absolute difference between
  the two people's 1–5 ratings, average that across a category, and
  scale it to a 0–100% similarity score. Overall score is the average
  of the four category scores.
- **Database:** SQLite via Python's built-in `sqlite3` module — no
  extra service needed, and the file is created automatically.
- **Possible extensions** if you want to expand it: user accounts /
  login, letting each person fill in their half via a shareable link
  instead of both typing on one screen, an admin view, or exporting
  results as PDF/CSV.
