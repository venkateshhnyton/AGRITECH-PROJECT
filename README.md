# AgriTech — farmer advisory prototype

A multi-page web prototype that helps a farmer pick crops from district-level soil, agromet and
minimum-support-price data. The frontend is static HTML/CSS/JS; an optional FastAPI service stores
submissions in Firebase Firestore.

> **Honest scope:** this is a hackathon-style prototype, not a trained AI system. The recommendation
> text is rule-based/sample data, and the "live" government endpoints are demo URLs reached through
> a public CORS proxy, so they can fail. The UI falls back to a guidance message when they do.

## What works

- Farmer form: district, land size, budget
- Attempts live lookups for soil type/pH, district crop advice and MSP rates
- Shows a consolidated recommendation (crops, MSP, helpline numbers) when the lookups succeed
- Falls back to the Punjab agriculture portal message when they do not
- Optional backend: `POST /submit-form/` writes a farmer record to Firestore and returns a simple
  budget split; `POST /submit` returns a sample crop/profit estimate

The frontend does **not** call the backend yet — they are two independent pieces.

## Stack

| Layer | Choice |
|---|---|
| Frontend | HTML, CSS, vanilla JavaScript |
| Backend (optional) | Python, FastAPI, Pydantic |
| Database | Firebase Firestore |
| Data sources | Punjab soil health, PAU agromet and Punjab Mandi Board demo endpoints via `corsproxy.io` |

## Run the frontend

```bash
python -m http.server 5500 --directory frontend
# open http://localhost:5500
```

No build step, no npm.

## Run the backend

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Download a Firebase service-account JSON from the Firebase console (it is gitignored), then:

```bash
export FIREBASE_CREDENTIALS="/absolute/path/to/service-account.json"
uvicorn backend.main:app --reload
# open http://127.0.0.1:8000/docs
```

The app refuses to start with a clear message if the credentials file is missing.

## API

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/` | Health message |
| `POST` | `/submit-form/` | Save `{name, email, landSize, location, budget}` to Firestore, return a budget split |
| `POST` | `/submit` | Return a sample recommendation for `{district, land_size, budget}` |

## Limitations

- No model is trained or shipped; "AI" in the original brief was aspirational.
- The government API URLs are placeholders and the CORS proxy is a third-party dependency.
- No authentication, validation beyond Pydantic types, or rate limiting.
- `frontend/farmer.gif` is ~20 MB, which dominates the repository size.
- No automated tests; `backend/test_firebase.py` is a manual Firestore smoke test.

## Layout

```
frontend/    static pages, styles, script.js
backend/     FastAPI app, Firebase init, smoke test
requirements.txt
.env.example
```
