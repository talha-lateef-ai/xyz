
import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")
st.write("Predict house prices using Machine Learning.")

# Load trained model
if os.path.exists("model.pkl"):
    model = joblib.load("model.pkl")
else:
    st.error("model.pkl not found! Please add the trained model.")
    st.stop()

st.subheader("Enter House Details")

area = st.number_input(
    "Area (Square Feet)",
    min_value=100,
    max_value=20000,
    value=2000
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=20,
    value=3
)

bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=1,
    max_value=20,
    value=2
)

if st.button("Predict House Price"):

    input_data = pd.DataFrame(
        [[area, bedrooms, bathrooms]],
        columns=["Area", "Bedrooms", "Bathrooms"]
    )

    prediction = model.predict(input_data)

    st.success(
        f"Estimated House Price: {prediction[0]:,.2f}"
    )

    st.info("Prediction completed successfully!")

st.caption("House Price Prediction | Linear Regression")
