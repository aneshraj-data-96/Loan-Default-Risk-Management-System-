import streamlit as st
import pandas as pd
import joblib

# === Load the trained model and feature names ===
model = joblib.load('C:\\Users\\Dhusyath\\Downloads\\PROJECTS_DA\\PROJECTS_DA\\Finance & Banking\\loan_risk_model.pkl')
feature_names = joblib.load('C:\\Users\\Dhusyath\\Downloads\\PROJECTS_DA\\PROJECTS_DA\\Finance & Banking\\model_features.pkl')

st.set_page_config(page_title="Loan Default Prediction Dashboard", layout="centered")

st.title("🏦 Loan Default Prediction")
st.write("Provide customer loan application details below:")

# === User Input Form ===
with st.form("loan_form"):
    loan_amount = st.number_input("Loan Amount", min_value=0)
    annual_income = st.number_input("Annual Income", min_value=0)
    annual_expenses = st.number_input("Annual Expenses", min_value=0)
    credit_score = st.slider("Credit Score", 300, 850, 600)

    approval_channel = st.selectbox("Approval Channel", ["Branch", "Online"])
    approval_status = st.selectbox("Approval Status", ["Approved", "Rejected"])
    co_applicant = st.selectbox("Co-Applicant Present", ["Yes", "No"])

    submitted = st.form_submit_button("Predict")

if submitted:
    # === Prepare input dictionary ===
    input_dict = {
        "Loan_Amount": loan_amount,
        "Annual_Income": annual_income,
        "Annual_Expenses": annual_expenses,
        "Credit_Score": credit_score,
        f"Approval_Channel_{approval_channel}": 1,
        f"Approval_Status_{approval_status}": 1,
        f"Co_Applicant_{co_applicant}": 1
    }

    # === Convert to DataFrame and encode ===
    input_df = pd.DataFrame([input_dict])
    input_df_encoded = pd.get_dummies(input_df)
    input_df_encoded = input_df_encoded.reindex(columns=feature_names, fill_value=0)

    # === Make Prediction ===
    prediction = model.predict(input_df_encoded)[0]
    prediction_label = "🚫 Defaulted" if prediction == 1 else "✅ Not Defaulted"

    # === Display result ===
    st.subheader("Prediction Result")
    st.success(f"The applicant is predicted to: **{prediction_label}**")
