import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("Prediction App")

# Inputs (now 5 features)
age = st.number_input("Age", min_value=0)
salary = st.number_input("Salary", min_value=0)
gender = st.selectbox("Gender", ["Male", "Female"])
experience = st.number_input("Experience (years)", min_value=0)
city = st.selectbox("City", ["Urban", "Rural"])

# Convert categorical to numeric
gender_val = 1 if gender == "Male" else 0
city_val = 1 if city == "Urban" else 0

if st.button("Predict"):
    input_data = np.array([[age, salary, gender_val, experience, city_val]])
    prediction = model.predict(input_data)
    st.success(f"Prediction: {prediction[0]}")
