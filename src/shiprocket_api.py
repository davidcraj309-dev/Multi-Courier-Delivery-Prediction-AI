import requests
import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


# 1. Authentication
@st.cache_data(ttl=3600, show_spinner=False)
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

    if response.status_code == 403:
        raise ValueError(
            "Shiprocket access forbidden. Check API user credentials "
            "and access permissions."
        )

    if response.status_code == 401:
        raise ValueError("Invalid Shiprocket email or password")

    response.raise_for_status()

    token = response.json().get("token")

    if not token:
        raise ValueError("Shiprocket authentication token not received")

    return token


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
    data = result.get("data") or {}

    return data.get("available_courier_companies", [])