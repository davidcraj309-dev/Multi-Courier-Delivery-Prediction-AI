from shiprocket_api import get_couriers
import pandas as pd

couriers = get_couriers(
    "600001",
    "560001",
    3,
    0
)

df = pd.DataFrame(couriers)

if df.empty:
    print("No couriers available")
else:
    print(df[[
        "courier_name",
        "rate",
        "estimated_delivery_days"
    ]])