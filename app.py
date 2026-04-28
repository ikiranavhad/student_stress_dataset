import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Title
st.title("ML Model Prediction App")

st.write("Enter input values to get prediction")

# Example inputs (edit based on your model features)
age = st.number_input("Enter Age", min_value=0, max_value=100, step=1)
salary = st.number_input("Enter Salary", min_value=0)

# Gender input (fixed issue: no negative input)
gender = st.selectbox("Select Gender", ["Male", "Female"])

# Convert gender to numeric
if gender == "Male":
    gender_val = 1
else:
    gender_val = 0

# Prediction button
if st.button("Predict"):
    try:
        # Input array (adjust order according to your model)
        input_data = np.array([[age, salary, gender_val]])

        prediction = model.predict(input_data)

        st.success(f"Prediction: {prediction[0]}")

    except Exception as e:
        st.error(f"Error: {e}")
