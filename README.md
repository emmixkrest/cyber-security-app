# IFYBUGSY Security Scanner (Web)

This repository contains a simple client-side web version of the `IFYBUGSY` security scanner originally implemented as a Python script.

Files added:

- `index.html` — main page
- `static/style.css` — basic styling
- `static/app.js` — client-side logic that mirrors the Python logic

Run locally (simple):

1. Start a static server in the project directory, for example with Python 3:

```bash
cd /path/to/assignmentpython
python3 -m http.server 8000
```

2. Open `http://localhost:8000` in your browser.

Notes:

- All scanning logic runs in your browser — no data is uploaded anywhere.
- The password is only used locally to evaluate strength; do not paste sensitive credentials if you are unsure.
