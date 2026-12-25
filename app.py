import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="wide"
)

# Load saved pipeline
@st.cache_resource
def load_model():
    return joblib.load("churn_model_pipeline.pkl")

model = load_model()

st.title("📊 Telco Customer Churn Prediction App")
st.write(
    "Customer details enter karein aur check karein ki customer ke churn (service chhodne) "
    "ke kitne chances hain."
)

# Sidebar for inputs
st.sidebar.header("Customer Details")

gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
senior_citizen = st.sidebar.selectbox("Senior Citizen", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
partner = st.sidebar.selectbox("Partner", ["Yes", "No"])
dependents = st.sidebar.selectbox("Dependents", ["Yes", "No"])

tenure = st.sidebar.slider("Tenure (Months)", 0, 72, 12)
phone_service = st.sidebar.selectbox("Phone Service", ["Yes", "No"])
multiple_lines = st.sidebar.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
internet_service = st.sidebar.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
online_security = st.sidebar.selectbox("Online Security", ["No", "Yes", "No internet service"])
online_backup = st.sidebar.selectbox("Online Backup", ["No", "Yes", "No internet service"])
device_protection = st.sidebar.selectbox("Device Protection", ["No", "Yes", "No internet service"])
tech_support = st.sidebar.selectbox("Tech Support", ["No", "Yes", "No internet service"])
streaming_tv = st.sidebar.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
streaming_movies = st.sidebar.selectbox("Streaming Movies", ["No", "Yes", "No internet service"])

contract = st.sidebar.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
paperless_billing = st.sidebar.selectbox("Paperless Billing", ["Yes", "No"])
payment_method = st.sidebar.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

monthly_charges = st.sidebar.number_input("Monthly Charges ($)", min_value=0.0, max_value=200.0, value=70.0, step=1.0)
total_charges = st.sidebar.number_input("Total Charges ($)", min_value=0.0, max_value=10000.0, value=float(tenure * monthly_charges), step=10.0)

# Build input DataFrame matching training columns
input_data = pd.DataFrame([{
    "gender": gender,
    "SeniorCitizen": senior_citizen,
    "Partner": partner,
    "Dependents": dependents,
    "tenure": tenure,
    "PhoneService": phone_service,
    "MultipleLines": multiple_lines,
    "InternetService": internet_service,
    "OnlineSecurity": online_security,
    "OnlineBackup": online_backup,
    "DeviceProtection": device_protection,
    "TechSupport": tech_support,
    "StreamingTV": streaming_tv,
    "StreamingMovies": streaming_movies,
    "Contract": contract,
    "PaperlessBilling": paperless_billing,
    "PaymentMethod": payment_method,
    "MonthlyCharges": monthly_charges,
    "TotalCharges": total_charges
}])

# Main layout
col1, col2 = st.columns([1.2, 1])

with col1:
    st.subheader("Selected Customer Profile")
    st.dataframe(input_data.T.rename(columns={0: "Value"}), use_container_width=True)

with col2:
    st.subheader("Prediction Result")
    if st.button("Predict Churn", type="primary", use_container_width=True):
        proba = model.predict_proba(input_data)[0][1]
        pred = int(proba >= 0.5)

        st.metric(label="Churn Probability", value=f"{proba * 100:.1f}%")
        st.progress(float(proba))

        if proba >= 0.70:
            st.error("⚠️ High Churn Risk: Is customer ke service chhodne ke kaafi chances hain.")
            st.info("**Suggested Action:** Long-term contract discount, priority tech support, ya loyalty offer pitch karein.")
        elif proba >= 0.40:
            st.warning("🟡 Medium Churn Risk: Yeh customer border line par hai.")
            st.info("**Suggested Action:** Personalized email/ad campaign aur add-on bundle offers bhejein.")
        else:
            st.success("✅ Low Churn Risk: Customer loyal aur satisfied lag raha hai.")
            st.info("**Suggested Action:** Referral bonus ya upgrade plans suggest kar sakte hain.")