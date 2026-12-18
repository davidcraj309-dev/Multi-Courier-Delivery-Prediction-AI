def recommend_couriers(df):

    df = df.copy()

    fastest = df.loc[
        df["Predicted Days"].idxmin()
    ]

    cheapest = df.loc[
        df["Shipping Cost"].idxmin()
    ]

    # Normalize shipping cost

    cost_range = (
        df["Shipping Cost"].max() -
        df["Shipping Cost"].min()
    )

    df["Cost Score"] = (
        df["Shipping Cost"] -
        df["Shipping Cost"].min()
    ) / (cost_range or 1)

    # Normalize delivery days

    days_range = (
        df["Predicted Days"].max() -
        df["Predicted Days"].min()
    )

    df["Time Score"] = (
        df["Predicted Days"] -
        df["Predicted Days"].min()
    ) / (days_range or 1)

    # Give equal importance to cost and speed

    df["Final Score"] = (
        df["Cost Score"] * 0.5 +
        df["Time Score"] * 0.5
    )

    balanced = df.loc[
        df["Final Score"].idxmin()
    ]

    return fastest, cheapest, balanced