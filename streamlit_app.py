# Telecom Customer Churn Prediction
# Author: Ankita Pandey
# Description: Streamlit UI for churn prediction

import streamlit as st
import requests

# App title
st.title("Customer Churn Predictor")
st.write("Fill in the customer details below to predict if they will churn or stay!")

# Customer Demographics
st.subheader("Customer Demographics")
gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", min_value=0, max_value=100)
senior_citizen = st.selectbox("Senior Citizen", ["Yes", "No"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])
number_of_dependents = st.number_input("Number of Dependents", min_value=0)
population = st.number_input("Population", min_value=0)

# Customer Loyalty
st.subheader("Customer Loyalty")
referred = st.selectbox("Referred a Friend", ["Yes", "No"])
number_of_referrals = st.number_input("Number of Referrals", min_value=0)
tenure = st.number_input("Tenure in Months", min_value=0)
offer = st.selectbox("Offer", ["None", "Offer A", "Offer B", "Offer C", "Offer D", "Offer E"])

# Services
st.subheader("Services")
phone_service = st.selectbox("Phone Service", ["Yes", "No"])
avg_long_distance = st.number_input("Avg Monthly Long Distance Charges")
multiple_lines = st.selectbox("Multiple Lines", ["Yes", "No"])
internet_service = st.selectbox("Internet Service", ["Yes", "No"])
internet_type = st.selectbox("Internet Type", ["Cable", "DSL", "Fiber Optic"])
avg_gb_download = st.number_input("Avg Monthly GB Download", min_value=0)
online_security = st.selectbox("Online Security", ["Yes", "No"])
online_backup = st.selectbox("Online Backup", ["Yes", "No"])
device_protection = st.selectbox("Device Protection Plan", ["Yes", "No"])
tech_support = st.selectbox("Premium Tech Support", ["Yes", "No"])
streaming_tv = st.selectbox("Streaming TV", ["Yes", "No"])
streaming_movies = st.selectbox("Streaming Movies", ["Yes", "No"])
streaming_music = st.selectbox("Streaming Music", ["Yes", "No"])
unlimited_data = st.selectbox("Unlimited Data", ["Yes", "No"])

# Billing
st.subheader("Billing")
contract = st.selectbox("Contract", ["Month-to-Month", "One Year", "Two Year"])
paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])
payment_method = st.selectbox("Payment Method", ["Bank Withdrawal", "Credit Card", "Mailed Check"])
monthly_charge = st.number_input("Monthly Charge")
total_charges = st.number_input("Total Charges")
total_refunds = st.number_input("Total Refunds")
total_extra_data = st.number_input("Total Extra Data Charges")
total_long_distance = st.number_input("Total Long Distance Charges")

# Predict button
if st.button("Predict"):

    # Convert Yes/No to 1/0
    def yn(val): return 1 if val == "Yes" else 0

    # Prepare data for API
    data = {
        "Gender": 1 if gender == "Female" else 0,
        "Age": int(age),
        "Senior_Citizen": yn(senior_citizen),
        "Married": yn(married),
        "Dependents": yn(dependents),
        "Number_of_Dependents": int(number_of_dependents),
        "Population": int(population),
        "Referred_a_Friend": yn(referred),
        "Number_of_Referrals": int(number_of_referrals),
        "Tenure_in_Months": int(tenure),
        "Phone_Service": yn(phone_service),
        "Avg_Monthly_Long_Distance_Charges": float(avg_long_distance),
        "Multiple_Lines": yn(multiple_lines),
        "Internet_Service": yn(internet_service),
        "Avg_Monthly_GB_Download": int(avg_gb_download),
        "Online_Security": yn(online_security),
        "Online_Backup": yn(online_backup),
        "Device_Protection_Plan": yn(device_protection),
        "Premium_Tech_Support": yn(tech_support),
        "Streaming_TV": yn(streaming_tv),
        "Streaming_Movies": yn(streaming_movies),
        "Streaming_Music": yn(streaming_music),
        "Unlimited_Data": yn(unlimited_data),
        "Paperless_Billing": yn(paperless_billing),
        "Monthly_Charge": float(monthly_charge),
        "Total_Charges": float(total_charges),
        "Total_Refunds": float(total_refunds),
        "Total_Extra_Data_Charges": int(total_extra_data),
        "Total_Long_Distance_Charges": float(total_long_distance),
        "Contract_Month_to_Month": 1 if contract == "Month-to-Month" else 0,
        "Contract_One_Year": 1 if contract == "One Year" else 0,
        "Contract_Two_Year": 1 if contract == "Two Year" else 0,
        "Offer_Offer_A": 1 if offer == "Offer A" else 0,
        "Offer_Offer_B": 1 if offer == "Offer B" else 0,
        "Offer_Offer_C": 1 if offer == "Offer C" else 0,
        "Offer_Offer_D": 1 if offer == "Offer D" else 0,
        "Offer_Offer_E": 1 if offer == "Offer E" else 0,
        "Internet_Type_Cable": 1 if internet_type == "Cable" else 0,
        "Internet_Type_DSL": 1 if internet_type == "DSL" else 0,
        "Internet_Type_Fiber_Optic": 1 if internet_type == "Fiber Optic" else 0,
        "Payment_Method_Bank_Withdrawal": 1 if payment_method == "Bank Withdrawal" else 0,
        "Payment_Method_Credit_Card": 1 if payment_method == "Credit Card" else 0,
        "Payment_Method_Mailed_Check": 1 if payment_method == "Mailed Check" else 0,
    }

    # Send data to FastAPI
    response = requests.post("http://127.0.0.1:8000/predict", json=data)
    result = response.json()

    # Display result
    st.subheader("Prediction Result:")
    if result["prediction"] == "Customer will Churn!":
        st.error("⚠️ Customer will Churn!")
    else:
        st.success("✅ Customer will Stay!")