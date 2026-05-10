# Telecom Customer Churn Prediction
# Author: Ankita Pandey
# Description: FastAPI endpoint to serve churn prediction model

from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load saved model
model = joblib.load('churn_model.joblib')

# Create FastAPI app
app = FastAPI()

# Define input data structure
class CustomerData(BaseModel):
    Gender: int
    Age: int
    Senior_Citizen: int
    Married: int
    Dependents: int
    Number_of_Dependents: int
    Population: int
    Referred_a_Friend: int
    Number_of_Referrals: int
    Tenure_in_Months: int
    Phone_Service: int
    Avg_Monthly_Long_Distance_Charges: float
    Multiple_Lines: int
    Internet_Service: int
    Avg_Monthly_GB_Download: int
    Online_Security: int
    Online_Backup: int
    Device_Protection_Plan: int
    Premium_Tech_Support: int
    Streaming_TV: int
    Streaming_Movies: int
    Streaming_Music: int
    Unlimited_Data: int
    Paperless_Billing: int
    Monthly_Charge: float
    Total_Charges: float
    Total_Refunds: float
    Total_Extra_Data_Charges: int
    Total_Long_Distance_Charges: float
    Contract_Month_to_Month: int
    Contract_One_Year: int
    Contract_Two_Year: int
    Offer_Offer_A: int
    Offer_Offer_B: int
    Offer_Offer_C: int
    Offer_Offer_D: int
    Offer_Offer_E: int
    Internet_Type_Cable: int
    Internet_Type_DSL: int
    Internet_Type_Fiber_Optic: int
    Payment_Method_Bank_Withdrawal: int
    Payment_Method_Credit_Card: int
    Payment_Method_Mailed_Check: int

# Prediction endpoint
@app.post("/predict")
def predict(data: CustomerData):

    # Prepare input data for model
    input_data = [[
        data.Gender, data.Age, data.Senior_Citizen,
        data.Married, data.Dependents, data.Number_of_Dependents,
        data.Population, data.Referred_a_Friend, data.Number_of_Referrals,
        data.Tenure_in_Months, data.Phone_Service,
        data.Avg_Monthly_Long_Distance_Charges, data.Multiple_Lines,
        data.Internet_Service, data.Avg_Monthly_GB_Download,
        data.Online_Security, data.Online_Backup,
        data.Device_Protection_Plan, data.Premium_Tech_Support,
        data.Streaming_TV, data.Streaming_Movies, data.Streaming_Music,
        data.Unlimited_Data, data.Paperless_Billing, data.Monthly_Charge,
        data.Total_Charges, data.Total_Refunds,
        data.Total_Extra_Data_Charges, data.Total_Long_Distance_Charges,
        data.Contract_Month_to_Month, data.Contract_One_Year,
        data.Contract_Two_Year, data.Offer_Offer_A, data.Offer_Offer_B,
        data.Offer_Offer_C, data.Offer_Offer_D, data.Offer_Offer_E,
        data.Internet_Type_Cable, data.Internet_Type_DSL,
        data.Internet_Type_Fiber_Optic,
        data.Payment_Method_Bank_Withdrawal,
        data.Payment_Method_Credit_Card,
        data.Payment_Method_Mailed_Check
    ]]

    # Make prediction
    prediction = model.predict(input_data)

    # Return result
    if prediction[0] == 1:
        result = "Customer will Churn!"
    else:
        result = "Customer will Stay!"

    return {"prediction": result}