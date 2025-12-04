Diwali Flask Site

This is a small Flask-based static site that serves HTML files from the
`templates/` folder and static assets from `static/`.

Quick start (Windows PowerShell):

1. Create a virtual environment and activate it

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies

```powershell
pip install -r requirements.txt
```

3. Run the app (development)

```powershell
# Optional: set host/port
$env:FLASK_RUN_HOST = '0.0.0.0'; $env:FLASK_RUN_PORT = '5000'
python .\app.py
```

4. Open http://127.0.0.1:5000/ in your browser.

Notes
- This project is intended for local development and demonstration. Use
  a production WSGI server (gunicorn, waitress, etc.) and set a stable
  `FLASK_SECRET` environment variable before deploying.
- Templates assume static assets are in `static/` and should use
  `{{ url_for('static', filename='...') }}` when referencing them.
