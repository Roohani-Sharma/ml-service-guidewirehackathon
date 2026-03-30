from fastapi import FastAPI
from risk import calculate_risk
from premium import calculate_premium
from loss import estimate_loss
from fraud import check_fraud

app = FastAPI()

@app.get("/")
def home():
    return {"message": "ML Service Running 🚀"}

@app.post("/predict")
def predict(data: dict):
    rainfall = data.get("rainfall", 0)
    aqi = data.get("aqi", 0)
    peak = data.get("peak", False)
    location = data.get("location", "normal")

    income = data.get("income", 100)
    hours = data.get("hours", 1)

    is_active = data.get("active", True)
    already_paid = data.get("paid", False)

    # ML Pipeline
    risk = round(calculate_risk(rainfall, aqi, peak, location))
    premium = calculate_premium(risk)
    loss = estimate_loss(income, hours)
    fraud = check_fraud(is_active, already_paid)

    return {
        "risk_score": round(risk),
        "weekly_premium": round(premium),
        "estimated_loss": int(loss),
        "fraud_flag": fraud
    }