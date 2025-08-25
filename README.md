# ❤️ Heart Disease Prediction System

## **Overview**

A machine learning-based system that predicts whether a patient has heart disease based on clinical features. The app is interactive, built with **Streamlit**, and uses a trained ML model for real-time predictions.

---

## **Features**

* Predict heart disease risk using patient data.
* User-friendly **Streamlit interface**.
* Fast predictions with a **pre-trained model (`heart_model.pkl`)**.

---

## **Model**

* Algorithm: Logistic Regression

* Accuracy: 0.80 on test data

* Input Features: age, sex, chest pain type, blood pressure, cholesterol, fasting blood sugar, resting ECG, max heart rate, exercise-induced angina, ST depression, slope, major vessels, thalassemia.

* Preprocessing includes encoding categorical features and handling missing values.

* Model saved with Joblib (heart_model.pkl) for instant predictions in the app.

---

## **Installation**

```bash
git clone https://github.com/shamaiem10/Heart-Disease-Prediction-System.git
cd Heart-Disease-Prediction-System
pip install -r requirements.txt
```

---

## **Run the App**

```bash
streamlit run app.py
```

---

## **Project Structure**

```
Heart-Disease-Prediction-System/
│
├─ app.py
├─ heart_model.pkl
├─ requirements.txt
└─ README.md
```

---

