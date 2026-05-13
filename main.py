from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import numpy as np
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Data(BaseModel):
    reviews: List[str]
    bookings: List[int]
    activity: List[int]

@app.get("/")
def home():
    return {"message": "Backend running 🚀"}

@app.post("/analyze")
def analyze(data: Data):

    # Review score
    positive = sum(
        1 for r in data.reviews
        if "good" in r.lower() or "great" in r.lower()
    )
    review_score = (positive / len(data.reviews)) * 100 if data.reviews else 0

    # Booking score
    booking_score = (
        (data.bookings[-1] / max(data.bookings)) * 100
        if data.bookings else 0
    )

    # Activity score
    activity_score = (
        (np.mean(data.activity) / max(data.activity)) * 100
        if data.activity else 0
    )

    # Health score
    health_score = (
        review_score * 0.4 +
        booking_score * 0.3 +
        activity_score * 0.3
    )

    # Problems
    problems = []
    if booking_score < 50:
        problems.append("Bookings are low")
    if review_score < 50:
        problems.append("Customer satisfaction is poor")
    if activity_score < 50:
        problems.append("Business activity is declining")

    if not problems:
        problems.append("No major issues detected")

    # Suggestions
    suggestions = [
        "Improve customer service",
        "Run marketing campaigns",
        "Offer discounts"
    ]

    return {
        "health_score": round(health_score, 2),
        "review_score": round(review_score, 2),
        "booking_score": round(booking_score, 2),
        "activity_score": round(activity_score, 2),
        "problems": problems,
        "suggestions": suggestions,
        "bookings": data.bookings
    }