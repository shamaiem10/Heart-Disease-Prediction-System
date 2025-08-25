import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("heart_model.pkl")

# Page config
st.set_page_config(page_title="Heart Disease Predictor ❤️", layout="centered")

# Title & Description
st.title("❤️ Heart Disease Prediction App")
st.markdown(
    """
    Welcome to the **Heart Health Checker**!  
    Fill in the details below and get an instant prediction about your risk of **heart disease**.  
    > ⚠️ *Disclaimer: This tool is for educational purposes only. Please consult a doctor for medical advice.*
    """,
    unsafe_allow_html=True
)

st.divider()

# --- Input Form ---
st.subheader("📝 Patient Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 20, 100, 50, help="Enter patient's age in years")
    sex = st.radio("Sex", ["Female (0)", "Male (1)"])
    cp = st.selectbox("Chest Pain Type", [0, 1, 2, 3],
                      help="0: Typical angina, 1: Atypical angina, 2: Non-anginal, 3: Asymptomatic")
    trestbps = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
    chol = st.number_input("Cholesterol (mg/dl)", 100, 600, 200)
    fbs = st.radio("Fasting Blood Sugar > 120mg/dl", ["No (0)", "Yes (1)"])

with col2:
    restecg = st.selectbox("Resting ECG Results", [0, 1, 2],
                           help="0: Normal, 1: ST-T abnormality, 2: LV hypertrophy")
    thalach = st.number_input("Max Heart Rate Achieved", 60, 220, 150)
    exang = st.radio("Exercise Induced Angina", ["No (0)", "Yes (1)"])
    oldpeak = st.number_input("ST Depression", 0.0, 6.0, 1.0, step=0.1)
    slope = st.selectbox("Slope of Peak Exercise ST", [0, 1, 2],
                         help="0: Upsloping, 1: Flat, 2: Downsloping")
    ca = st.selectbox("Number of Major Vessels Colored", [0, 1, 2, 3, 4])
    thal = st.selectbox("Thalassemia", [1, 2, 3],
                        help="1: Normal, 2: Fixed defect, 3: Reversible defect")

# Convert categorical text inputs to numbers
sex = 1 if "Male" in sex else 0
fbs = 1 if "Yes" in fbs else 0
exang = 1 if "Yes" in exang else 0

# --- Prediction ---
st.divider()
st.subheader("🔮 Prediction Result")

if st.button("🧾 Predict"):
    features = np.array([[age, sex, cp, trestbps, chol, fbs, restecg, thalach,
                          exang, oldpeak, slope, ca, thal]])
    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("⚠️ **High Risk of Heart Disease Detected!**\n\nPlease consult a cardiologist immediately.")
        st.markdown("💡 *Tips: Maintain a healthy diet, exercise regularly, and schedule a medical check-up.*")
    else:
        st.success("✅ **No Heart Disease Detected**\n\nYou seem safe, but keep monitoring your health!")
        st.markdown("💡 *Tips: Continue regular exercise, balanced diet, and routine check-ups.*")

st.divider()
st.caption("Made with ❤️ using Streamlit & Machine Learning")
