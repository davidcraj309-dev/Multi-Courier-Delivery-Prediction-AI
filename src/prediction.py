import pandas as pd
import joblib
from pathlib import Path

# Load saved models
BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(
    BASE_DIR / "models" / "courier_delivery_prediction_model.pkl"
)

model_features = joblib.load(
    BASE_DIR / "models" / "model_features.pkl"
)


def predict_delivery(
    pickup_city,
    delivery_city,
    pickup_pincode,
    delivery_pincode,
    weight,
    cod,
    courier,
    cost
):

    shipment = pd.DataFrame({
        "pickup_city": [pickup_city],
        "delivery_city": [delivery_city],
        "pickup_pincode": [str(pickup_pincode)],
        "delivery_pincode": [str(delivery_pincode)],
        "package_weight_kg": [weight],
        "cod": [cod],
        "courier_partner": [courier],
        "shipping_cost": [cost]
    })

    encoded = pd.get_dummies(shipment, dtype=int)

    # Check for categories not seen during training
    unknown = set(encoded.columns) - set(model_features)

    if unknown:
        raise ValueError(f"Unsupported model inputs: {unknown}")

    encoded = encoded.reindex(
        columns=model_features,
        fill_value=0
    )

    prediction = model.predict(encoded)

    return round(float(prediction[0]), 2)