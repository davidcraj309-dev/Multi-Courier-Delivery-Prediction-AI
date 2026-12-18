import requests
import os
from dotenv import load_dotenv

load_dotenv()


# Authentication
def get_token():

    response = requests.post(
        "https://apiv2.shiprocket.in/v1/external/auth/login",
        json={
            "email": os.getenv("SHIPROCKET_EMAIL"),
            "password": os.getenv("SHIPROCKET_PASSWORD")
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()["token"]


# Fetch live courier partners
def get_couriers(pickup, delivery, weight, cod):

    response = requests.get(
        "https://apiv2.shiprocket.in/v1/external/courier/serviceability/",
        headers={"Authorization": f"Bearer {get_token()}"},
        params={
            "pickup_postcode": pickup,
            "delivery_postcode": delivery,
            "weight": weight,
            "cod": cod
        },
        timeout=30
    )

    result = response.json()

    if not response.ok or not result.get("data"):
        raise ValueError(result.get("message", "No courier data available"))

    return result["data"].get("available_courier_companies", [])