import requests
import os
from dotenv import load_dotenv
from dotenv import load_dotenv

load_dotenv()


# 1. Authentication
def get_token():

    email = os.getenv("SHIPROCKET_EMAIL")
    password = os.getenv("SHIPROCKET_PASSWORD")

    if not email or not password:
        raise ValueError("Shiprocket credentials are missing")

    response = requests.post(
        "https://apiv2.shiprocket.in/v1/external/auth/login",
        json={
            "email": email,
            "password": password
        },
        timeout=30
    )

    response.raise_for_status()

    return response.json()["token"]


# 2. Fetch live courier partners
def get_couriers(pickup, delivery, weight, cod):

    token = get_token()

    response = requests.get(
        "https://apiv2.shiprocket.in/v1/external/courier/serviceability/",
        headers={
            "Authorization": f"Bearer {token}"
        },
        params={
            "pickup_postcode": pickup,
            "delivery_postcode": delivery,
            "weight": weight,
            "cod": cod
        },
        timeout=30
    )

    response.raise_for_status()

    result = response.json()

    return result.get("data", {}).get(
        "available_courier_companies", []
    )