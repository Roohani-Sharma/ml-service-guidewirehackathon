import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# Load dataset
df = pd.read_csv("data.csv")

X = df[["rainfall", "aqi", "temperature", "peak_hour", "location_risk"]]
y = df["risk_score"]

# Train model
model = RandomForestRegressor(n_estimators=50, random_state=42)
model.fit(X, y)

def predict_risk(rainfall, aqi, temperature, peak, location_risk):
    pred = model.predict([[rainfall, aqi, temperature, int(peak), location_risk]])
    return max(0, min(round(pred[0], 2), 1.0))

feature_names = ["rainfall", "aqi", "temperature", "peak_hour", "location_risk"]

def get_feature_importance():
    importance = model.feature_importances_
    return dict(zip(feature_names, importance))