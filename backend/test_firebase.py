"""Manual Firestore smoke test: writes one document to the `farmers` collection.

Run only after configuring FIREBASE_CREDENTIALS:

    python backend/test_firebase.py
"""

import os
from pathlib import Path

import firebase_admin
from firebase_admin import credentials, firestore

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CREDENTIALS = BASE_DIR / "agritech2-83807-firebase-adminsdk-fbsvc-e8016253d0.json"
CREDENTIALS_PATH = Path(os.getenv("FIREBASE_CREDENTIALS", str(DEFAULT_CREDENTIALS)))

if not CREDENTIALS_PATH.exists():
    raise SystemExit(
        f"Firebase service-account JSON not found at {CREDENTIALS_PATH}. "
        "Set FIREBASE_CREDENTIALS to its path."
    )

if not firebase_admin._apps:
    firebase_admin.initialize_app(credentials.Certificate(str(CREDENTIALS_PATH)))

db = firestore.client()

_, doc_ref = db.collection("farmers").add(
    {
        "name": "Test Farmer",
        "email": "test@example.com",
        "location": "Test Location",
    }
)

print(f"Wrote test document {doc_ref.id} to Firestore.")
