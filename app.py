import streamlit as st
import pickle
import numpy as np

st.set_page_config(page_title="House Price Predictor")

st.title("🏠 House Price Prediction")
st.markdown("### Predict price based on city & house details")

# Load files
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Inputs
area = st.number_input("Area (sq ft)", min_value=100)
bhk = st.slider("BHK", 1, 10, 2)

# City dropdown
city_columns = [col for col in columns if "city_" in col or "City_" in col]
cities = [col.replace("City_", "") for col in city_columns]

city = st.selectbox("Select City", cities)

# Prediction
if st.button("Predict Price"):
    input_data = np.zeros(len(columns))

    if "Size_in_SqFt" in columns:
        input_data[list(columns).index("Size_in_SqFt")] = area

    if "BHK" in columns:
        input_data[list(columns).index("BHK")] = bhk

    city_col = "City_" + city
    if city_col in columns:
        input_data[list(columns).index(city_col)] = 1

    # Scale
    input_data = scaler.transform([input_data])

    prediction = model.predict(input_data)[0]

    st.success(f"Estimated Price: ₹ {round(prediction, 2)} Lakhs")

    # Extra feature
    price_per_sqft = prediction / area
    st.info(f"Approx Price per Sq Ft: ₹ {round(price_per_sqft, 2)} Lakhs")