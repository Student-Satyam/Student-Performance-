import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("random.pkl")

st.title("Student Exam Score Predictor app by Satyam 🎓")

# User Inputs
hours_studied = st.number_input("Hours Studied", min_value=0.0, max_value=24.0)
sleep_hours = st.number_input("Sleep Hours", min_value=0.0, max_value=24.0)
attendance_percent = st.number_input("Attendance Percent", min_value=0.0, max_value=100.0)
previous_scores = st.number_input("Previous Scores", min_value=0.0, max_value=100.0)

if st.button("Predict Score"):
    input_data = pd.DataFrame([[hours_studied, sleep_hours, attendance_percent, previous_scores]],
                              columns=["hours_studied", "sleep_hours", "attendance_percent", "previous_scores"])
    
    prediction = model.predict(input_data)[0]
    st.success(f"📘 Predicted Exam Score: {round(prediction, 2)}")
