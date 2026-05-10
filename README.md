# Telecom Customer Churn Prediction 🔮

## About The Project
A complete end-to-end Machine Learning system that predicts 
whether a telecom customer will churn or stay based on their 
usage patterns and account information.

## Technologies Used
- Python
- Pandas
- Scikit-learn (Random Forest Classifier)
- FastAPI
- Streamlit
- Joblib

## Project Structure
- telco_churn_analysis.py → Data preprocessing and model training
- app.py → FastAPI REST API
- streamlit_app.py → Streamlit web interface

## How To Run

### 1. Install requirements
pip install pandas scikit-learn fastapi uvicorn streamlit joblib requests

### 2. Train the model
python telco_churn_analysis.py

### 3. Run FastAPI
python -m uvicorn app:app --reload

### 4. Run Streamlit
python -m streamlit run streamlit_app.py

### 5. Open browser
http://localhost:8501

## Model Performance
- Algorithm: Random Forest Classifier
- Accuracy: 83%
- Test Size: 20%

## How It Works
1. Customer details are entered in Streamlit form
2. Data is sent to FastAPI endpoint
3. ML model makes prediction
4. Result is displayed on screen