import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000")

st.title("Iris Classifier")

with st.form("iris"):
    features = [
        st.number_input("Sepal length (cm)", 0.1, 10.0, 5.1, 0.1),
        st.number_input("Sepal width (cm)", 0.1, 10.0, 3.5, 0.1),
        st.number_input("Petal length (cm)", 0.1, 10.0, 1.4, 0.1),
        st.number_input("Petal width (cm)", 0.1, 10.0, 0.2, 0.1),
    ]
    submitted = st.form_submit_button("Predict")

if submitted:
    try:
        response = requests.post(f"{API_URL}/predict", json={"feature_array": features}, timeout=10)
        response.raise_for_status()
        species = response.json()["prediction"]["class_name"]
        st.success(f"Predicted species: {species}")
    except requests.HTTPError:
        st.error(f"API error {response.status_code}: {response.text}")
    except requests.RequestException as e:
        st.error(f"Could not reach the API: {e}")
