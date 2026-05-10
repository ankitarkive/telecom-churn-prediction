# Telecom Customer Churn Prediction
# Author: Ankita Pandey
# Description: ML model to predict customer churn

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

# STEP 1: LOAD DATA
df = pd.read_csv("telco.csv")
print("Dataset loaded successfully!")
print(f"Shape: {df.shape}")
print(df.head(5))
print(df.info())
print(df.describe())

# STEP 2: DROP UNNECESSARY COLUMNS
# Dropping identifiers, leakage columns, and redundant columns
df = df.drop(columns=[
    'Customer ID', 'Quarter', 'Latitude', 'Longitude',
    'City', 'Zip Code', 'Churn Reason', 'Churn Score',
    'Churn Category', 'Customer Status', 'CLTV',
    'Satisfaction Score', 'Country', 'State',
    'Under 30', 'Total Revenue'
])

print(f"\nAfter dropping columns: {df.shape}")

# STEP 3: ENCODE BINARY COLUMNS (Yes/No to 1/0)
binary_columns = [
    'Married', 'Senior Citizen', 'Referred a Friend',
    'Dependents', 'Streaming Movies', 'Phone Service',
    'Multiple Lines', 'Internet Service', 'Online Security',
    'Online Backup', 'Device Protection Plan', 'Paperless Billing',
    'Streaming TV', 'Churn Label', 'Streaming Music',
    'Premium Tech Support', 'Unlimited Data'
]

df['Gender'] = df['Gender'].replace({'Male': 0, 'Female': 1})

for col in binary_columns:
    df[col] = df[col].replace({'No': 0, 'Yes': 1})

print("Binary columns encoded successfully!")

# STEP 4: ONE HOT ENCODE CATEGORICAL COLUMNS
df = pd.get_dummies(df, columns=['Contract'])
df = pd.get_dummies(df, columns=['Offer'])
df = pd.get_dummies(df, columns=['Internet Type'])
df = pd.get_dummies(df, columns=['Payment Method'])

df = df.astype(int)
print(f"Final dataset shape: {df.shape}")

# STEP 5: SPLIT FEATURES AND TARGET
X = df[[
    'Gender', 'Age', 'Senior Citizen', 'Married', 'Dependents',
    'Number of Dependents', 'Population', 'Referred a Friend',
    'Number of Referrals', 'Tenure in Months', 'Phone Service',
    'Avg Monthly Long Distance Charges', 'Multiple Lines',
    'Internet Service', 'Avg Monthly GB Download', 'Online Security',
    'Online Backup', 'Device Protection Plan', 'Premium Tech Support',
    'Streaming TV', 'Streaming Movies', 'Streaming Music',
    'Unlimited Data', 'Paperless Billing', 'Monthly Charge',
    'Total Charges', 'Total Refunds', 'Total Extra Data Charges',
    'Total Long Distance Charges', 'Contract_Month-to-Month',
    'Contract_One Year', 'Contract_Two Year', 'Offer_Offer A',
    'Offer_Offer B', 'Offer_Offer C', 'Offer_Offer D', 'Offer_Offer E',
    'Internet Type_Cable', 'Internet Type_DSL', 'Internet Type_Fiber Optic',
    'Payment Method_Bank Withdrawal', 'Payment Method_Credit Card',
    'Payment Method_Mailed Check'
]]

y = df['Churn Label']

# STEP 6: TRAIN TEST SPLIT
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    shuffle=True
)

print(f"Training samples: {X_train.shape[0]}")
print(f"Testing samples: {X_test.shape[0]}")

# STEP 7: TRAIN MODEL
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
print("Model trained successfully!")

# STEP 8: EVALUATE MODEL
y_pred = rf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {accuracy:.2f}")
print(classification_report(y_test, y_pred))

# STEP 9: SAVE MODEL
joblib.dump(rf, 'churn_model.joblib')
print("Model saved successfully!")