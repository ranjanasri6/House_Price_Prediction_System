import streamlit as st
import pandas as pd
import pickle

# Page Configuration
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Load Machine Learning Model
with open('house_price_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Application Title
st.title("🏠 House Price Prediction System")

st.write(
    "Welcome! Enter your house details below "
    "to predict its estimated price."
)

st.divider()

# User Inputs
st.subheader("Enter Property Details")

area = st.number_input(
    "House Area (sq. ft.)",
    min_value=100,
    max_value=10000,
    value=2000
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=10,
    value=3
)

bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=1,
    max_value=10,
    value=2
)

age = st.number_input(
    "House Age (years)",
    min_value=0,
    max_value=100,
    value=5
)

# Prediction Button
if st.button("Predict House Price"):

    input_data = pd.DataFrame({
        'Area': [area],
        'Bedrooms': [bedrooms],
        'Bathrooms': [bathrooms],
        'Age': [age]
    })

    predicted_price = model.predict(input_data)

    st.success("Prediction Completed!")

    st.subheader("Estimated House Price")

    st.metric(
        label="Predicted Price",
        value=f"₹ {predicted_price[0]:,.2f}"
    )

    st.info(
        "This prediction is an estimate generated "
        "using a Linear Regression Machine Learning model."
    )

st.divider()

st.caption("Developed using Python, Scikit-learn and Streamlit.")