import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("model.pkl")

# Title
st.title("Graduate Admission Predictor")
st.write("Predict your chances of admission into US universities")

# Input fields
gre = st.slider("GRE Score", 260, 340, 300)
toefl = st.slider("TOEFL Score", 0, 120, 100)
rating = st.slider("University Rating", 1, 5, 3)
sop = st.slider("SOP Strength", 1.0, 5.0, 3.0)
lor = st.slider("LOR Strength", 1.0, 5.0, 3.0)
cgpa = st.slider("CGPA", 0.0, 10.0, 8.0)
research = st.selectbox("Research Experience", [0, 1])

# Predict button
if st.button("Predict Admission Chance"):
    
    input_data = np.array([[gre, toefl, rating, sop, lor, cgpa, research]])
    
    prediction = model.predict(input_data)[0]
    
    st.subheader(f" Chance of Admission: {round(prediction*100, 2)}%")
    
    if prediction > 0.75:
        st.success("High Chances ")
    elif prediction > 0.5:
        st.warning("Moderate Chances ")
    else:
        st.error("Low Chances ")