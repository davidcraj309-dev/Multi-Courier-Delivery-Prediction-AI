import streamlit as st
import pandas as pd

from src.shiprocket_api import get_couriers
from src.prediction import predict_delivery
from src.recommendation import recommend_couriers
from src.ai_assistant import generate_insights


# Step 1: Page Configuration

st.set_page_config(page_title="AI Courier Intelligence", layout="wide")

st.title("AI Courier Intelligence")
st.subheader("Delivery Prediction & Courier Recommendation")

st.info(
    "Delivery days are predicted using Decision Tree Regression. "
    "Shipping costs come from Shiprocket API."
)


# Step 2: Customer Input

col1, col2 = st.columns(2)

with col1:
    pickup_city = st.text_input("Pickup City", "Chennai")
    pickup = st.text_input("Pickup PIN Code", "600001")
    weight = st.number_input("Package Weight (kg)", min_value=0.1, value=1.0)

with col2:
    delivery_city = st.text_input("Delivery City", "Bangalore")
    delivery = st.text_input("Delivery PIN Code", "560001")
    payment = st.selectbox("Payment Type", ["Prepaid", "COD"])

cod = 1 if payment == "COD" else 0


# Step 3: API Data and ML Prediction

if st.button("Predict & Recommend Couriers"):

    try:
        couriers = get_couriers(pickup, delivery, weight, cod)

        results = []

        for courier in couriers:

            name = courier.get("courier_name", "Unknown Courier")

            try:
                cost = float(courier["rate"])

                days = predict_delivery(
                    pickup_city, delivery_city,
                    pickup, delivery, weight,
                    cod, name, cost
                )

                results.append({
                    "Courier Partner": name,
                    "Shipping Cost": cost,
                    "Predicted Days": days
                })

            except (ValueError, KeyError, TypeError):
                st.warning(f"Skipped {name}")

        df = pd.DataFrame(results)

        if not df.empty:

            st.success("Delivery Days Predicted by Decision Tree Regression")


            # Step 4: Courier Recommendations

            fastest, cheapest, balanced = recommend_couriers(df)

            st.header("Courier Recommendations")
            st.caption("Based on couriers with successful ML predictions.")

            c1, c2, c3 = st.columns(3)

            c1.metric("Fastest Courier", fastest["Courier Partner"])
            c1.caption(f"ML Prediction: {fastest['Predicted Days']} days")

            c2.metric("Cheapest Courier", cheapest["Courier Partner"])
            c2.caption(f"Shipping Cost: ₹{cheapest['Shipping Cost']:.2f}")

            c3.metric("Balanced Courier", balanced["Courier Partner"])

            if len(df) == 1:
                st.info("Only one courier has a supported prediction.")


            # Step 5: Comparison Table

            st.header("Courier Comparison")

            st.dataframe(df.rename(columns={
                "Shipping Cost": "Shipping Cost (Shiprocket API)",
                "Predicted Days": "Delivery Days (ML Model)"
            }), hide_index=True)


            # Step 6: Charts

            st.subheader("ML Predicted Delivery Days")
            st.bar_chart(df.set_index("Courier Partner")["Predicted Days"])

            st.subheader("Shiprocket API Shipping Costs")
            st.bar_chart(df.set_index("Courier Partner")["Shipping Cost"])


            # Step 7: AI Courier Assistant

            st.divider()

            st.header("AI Courier Assistant")

            st.caption("Powered by OpenAI & Generative AI")

            st.write(
                "AI-generated insights based on courier shipping costs, "
                "ML-predicted delivery days and available courier options."
            )

            try:
                with st.spinner("Analyzing courier data..."):

                    insights = generate_insights(df)

                    st.markdown(insights)

            except Exception:
                st.warning("AI Assistant unavailable.")

        else:
            st.warning("No courier predictions available.")

    except Exception as e:
        st.error(str(e))


st.caption(
    "ML predictions approximate historical Shiprocket estimates, "
    "not actual delivery durations."
)
