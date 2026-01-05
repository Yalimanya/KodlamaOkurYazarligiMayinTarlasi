# Mayın Tarlası - Backend

Flask backend with SQLite storing scores.

Quick start:

1. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run the app:

```bash
python app.py
```

3. Endpoints:
- `POST /save-score` JSON body `{ "username": "name", "time": 12.34 }`
- `GET /leaderboard` returns top 10 scores as JSON
- `GET /` serves `templates/index.html`
