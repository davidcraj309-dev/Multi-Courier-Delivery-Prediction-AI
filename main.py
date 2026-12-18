import requests
import os
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

#API Login

url = "https://apiv2.shiprocket.in/v1/external/auth/login" # API endpoint.

data = {
    "email": os.getenv("SHIPROCKET_EMAIL"),
    "password": os.getenv("SHIPROCKET_PASSWORD") # os.getenv() retrieves your email and password from the environment.
}

response = requests.post(url, json=data, timeout=30)
response.raise_for_status()

token = response.json()["token"]

print("API Connected Successfully")


# Shipment Details

url = "https://apiv2.shiprocket.in/v1/external/courier/serviceability/"

headers = {"Authorization": "Bearer " + token} ## The server needs to verify that your application has permission to access courier information.

params = {
    "pickup_postcode": "600001",
    "delivery_postcode": "560001",
    "weight": 2,
    "cod": 0
}


#  Get Courier Data

response = requests.get(
    url, headers=headers, params=params, timeout=30 # Retrieve information from a server
)

response.raise_for_status() # Check HTTP error
result = response.json()

if not result.get("data"):
    raise ValueError(result.get("message", "No courier data"))

couriers = result["data"]["available_courier_companies"]


#Create Dataset

records = []

for courier in couriers:

    records.append({
        "courier_partner": courier["courier_name"],
        "pickup_pincode": params["pickup_postcode"],
        "delivery_pincode": params["delivery_postcode"],
        "package_weight_kg": params["weight"],
        "shipping_cost": courier["rate"],
        "estimated_delivery_days": courier.get("estimated_delivery_days")
    })


# Save CSV

df = pd.DataFrame(records)

# Save live API data for testing and debugging
df.to_csv("courier_live_data.csv", index=False)

print(df)
print("CSV Created Successfully")