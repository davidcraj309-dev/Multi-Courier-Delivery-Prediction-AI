import pandas as pd
from src.shiprocket_api import get_couriers

try:

    # Fetch live courier details
    couriers = get_couriers(
        "600001",
        "560001",
        3,
        0
    )

    # Convert into DataFrame
    df = pd.DataFrame(couriers)

    # Display courier details
    if df.empty:
        print("No couriers available")

    else:
        print("Shiprocket API connected successfully!")

        columns = [
            "courier_name",
            "rate",
            "estimated_delivery_days"
        ]

        print(df.reindex(columns=columns).to_string(index=False))

except Exception as e:
    print("Shiprocket API Error:", e)