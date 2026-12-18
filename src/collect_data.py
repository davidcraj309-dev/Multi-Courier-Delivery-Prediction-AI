### **Import libraries and connect API**
import requests
import os
import pandas as pd
import time

from dotenv import load_dotenv
# Import product to generate all possible combinations
from itertools import product

### **Connect to Shiprocket API**

load_dotenv()

url = "https://apiv2.shiprocket.in/v1/external/auth/login"

## Prepare login credentials

data = {
    "email": os.getenv("SHIPROCKET_EMAIL"),
    "password": os.getenv("SHIPROCKET_PASSWORD")
}

## Send POST request

response = requests.post(url, json=data, timeout=30)

response.raise_for_status() 

token = response.json()["token"]

headers = {"Authorization": f"Bearer {token}"}

print("API Connected Successfully")

## parameterized API data collection

### **Define shipment details**  
cities = {                           ## API parameters
    "Chennai": "600001",
    "Bangalore": "560001",
    "Mumbai": "400001",
    "Delhi": "110001",
    "Hyderabad": "500001",
    "Kolkata": "700001",
    "Pune": "411001",
    "Ahmedabad": "380001",
    "Coimbatore": "641001",
    "Madurai": "625001",
    "Trichy": "620001",
    "Salem": "636001",
    "Kochi": "682001",
    "Jaipur": "302001",
    "Lucknow": "226001",
    "Surat": "395003",
    "Nagpur": "440001",
    "Patna": "800001",
    "Bhopal": "462001",
    "Visakhapatnam": "530001"
} 

weights = [0.5, 1, 2, 3, 5]

payment_types = [0, 1]


### **Load existing dataset**

file_name = "courier_large_dataset.csv"

TARGET_ROWS = 10000
MAX_REQUESTS = 100

request_count = 0

if os.path.exists(file_name):
    df = pd.read_csv(file_name) # Load existing data
else:
    df = pd.DataFrame() # Create empty dataset

print("Existing Rows:", len(df))

completed = set()

if not df.empty:
    completed = set(zip(
        df["pickup_city"],
        df["delivery_city"],
        df["package_weight_kg"],
        df["cod"]
    ))

### **Collect courier data**

courier_url = "https://apiv2.shiprocket.in/v1/external/courier/serviceability/"

for pickup, delivery, weight, cod in product( # Import product to generate all possible combinations
    cities, cities, weights, payment_types
):

    # Stop collection
    if len(df) >= TARGET_ROWS or request_count >= MAX_REQUESTS:
        break

    # Skip same city
    if pickup == delivery:
        continue

    # Skip already collected data
    if (pickup, delivery, weight, cod) in completed:
        continue

    # Shipment information
    params = {
        "pickup_postcode": cities[pickup],
        "delivery_postcode": cities[delivery],
        "weight": weight,
        "cod": cod
    }

    # Send request
    response = requests.get(
        courier_url,
        headers=headers,
        params=params,
        timeout=30
    )

    request_count += 1  # Increase the API request count by 1

    if response.status_code != 200:
        print("API Error:", response.status_code)
        break

    # Convert JSON response into Python data
    api_data = response.json()

    # Extract data dictionary
    shipment_data = api_data.get("data", {})

    # Extract available courier companies
    couriers = shipment_data.get("available_courier_companies", [])

    # Use an empty list if courier information is unavailable
    if not couriers:
        couriers = []

    # Create an empty list to store courier records
    records = []

    for courier in couriers:

        records.append({
            "pickup_city": pickup,
            "delivery_city": delivery,
            "pickup_pincode": cities[pickup],
            "delivery_pincode": cities[delivery],
            "package_weight_kg": weight,
            "cod": cod,
            "courier_partner": courier.get("courier_name"),
            "shipping_cost": courier.get("rate"),
            "estimated_delivery_days": courier.get("estimated_delivery_days")
        })

    # Convert to DataFrame and save
    if records:

        new_data = pd.DataFrame(records)

        df = pd.concat([df, new_data], ignore_index=True)

        df = df.drop_duplicates()

        df = df.head(TARGET_ROWS)

        df.to_csv(file_name, index=False)

        completed.add((pickup, delivery, weight, cod))

    print("Total Rows:", len(df))

    time.sleep(2)


### **Display final result**


print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))
print("Collection Finished")