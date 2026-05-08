from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()
model = joblib.load('../model/surge_model.pkl')

class RideRequest(BaseModel):
    hour: int
    day_of_week: int
    month: int
    is_weekend: int
    is_rush_hour: int
    pickup_longitude: float
    pickup_latitude: float
    passenger_count: int

@app.get("/")
def home():
    return {"message": "Surge Pricing Predictor API Ongoing!"}

@app.post("/predict")
def predict(data: RideRequest):
    features = [[
        data.hour, data.day_of_week, data.month,
        data.is_weekend, data.is_rush_hour,
        data.pickup_longitude, data.pickup_latitude,
        data.passenger_count
    ]]
    fare = model.predict(features)[0]
    surge = round(float(fare) / 10, 2)
    return {
        "predicted_fare": round(float(fare), 2),
        "surge_multiplier": surge,
        "price_level": "High 🔴" if surge > 1.5 else "Normal 🟢"
    }