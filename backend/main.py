"""AgriTech FastAPI backend: stores farmer submissions in Firestore."""

import os
from pathlib import Path

import firebase_admin
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from firebase_admin import credentials, firestore
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CREDENTIALS = BASE_DIR / "agritech2-83807-firebase-adminsdk-fbsvc-e8016253d0.json"
CREDENTIALS_PATH = Path(os.getenv("FIREBASE_CREDENTIALS", str(DEFAULT_CREDENTIALS)))

if not CREDENTIALS_PATH.exists():
    raise RuntimeError(
        "Firebase service-account JSON not found. Download it from the Firebase console "
        f"and set FIREBASE_CREDENTIALS (looked at {CREDENTIALS_PATH})."
    )

if not firebase_admin._apps:
    firebase_admin.initialize_app(credentials.Certificate(str(CREDENTIALS_PATH)))

db = firestore.client()

app = FastAPI(title="AgriTech API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Farmer(BaseModel):
    name: str
    email: str
    landSize: float
    location: str
    budget: float


class FarmerInput(BaseModel):
    district: str
    land_size: float
    budget: float


@app.get("/")
def home():
    return {"message": "AgriTech API is running"}


@app.post("/submit-form/")
async def submit_form(farmer: Farmer):
    try:
        _, doc_ref = db.collection("farmers").add(farmer.model_dump())
        return {
            "message": "Data saved successfully!",
            "doc_id": doc_ref.id,
            "recommendations": {
                "crops": ["Wheat", "Vegetables"],
                "budget_allocation": {
                    "seeds": farmer.budget * 0.4,
                    "equipment": farmer.budget * 0.3,
                },
            },
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/submit")
async def process_farmer_data(data: FarmerInput):
    return {
        "message": "Data received",
        "recommendation": {
            "district": data.district,
            "recommended_crops": ["Wheat", "Rice", "Maize"],
            "estimated_profit": data.land_size * 5000,
        },
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
