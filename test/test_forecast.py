import joblib

model = joblib.load("models/forecast_model.pkl")

features = [
    "temp",
    "promo",
    "event",
    "month",
    "dayofweek",
    "sku_encoded",
    "region_encoded"
]

for f, score in zip(features, model.feature_importances_):
    print(f, score)