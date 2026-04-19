📊 Telecom Customer Churn Prediction
🚀 Project Overview

This project focuses on predicting whether a customer is likely to churn (leave the service) or stay using machine learning techniques. The model analyzes customer behavior and usage patterns to identify customers at high risk of churn.

🎯 Objective
Predict customer churn using historical telecom data
Help businesses identify at-risk customers
Enable proactive retention strategies
📂 Dataset
Telecom Customer Dataset
Contains customer details such as:
Account information
Call usage (day, evening, night, international)
Customer service interactions
Subscription plans
🛠️ Technologies Used
Python
Pandas, NumPy
Scikit-learn
FastAPI (for deployment)
Joblib (model saving/loading)
🔍 Features Used
Account Length
Area Code
International Plan
Voice Mail Plan
Number of Voice Mail Messages
Total Day / Evening / Night Minutes, Calls, Charges
Total International Usage
Customer Service Calls
⚙️ Model Building
Data preprocessing and cleaning
Label Encoding for categorical variables
Model training using machine learning algorithms
Model evaluation using:
Accuracy
Precision
Recall
F1-score
📈 Model Performance

Example results:

Accuracy: ~87%
Precision: ~63%
Recall: ~88%
F1 Score: ~74%
🌐 API Deployment (FastAPI)
▶️ Run the API
uvicorn app:app --reload
📥 Endpoint
POST /
📌 Sample Request JSON
{
  "account length": 120,
  "area code": 415,
  "international plan": 1,
  "voice mail plan": 0,
  "number vmail messages": 25,
  "total day minutes": 200.5,
  "total day calls": 110,
  "total day charge": 34.08,
  "total eve minutes": 150.3,
  "total eve calls": 99,
  "total eve charge": 12.78,
  "total night minutes": 180.0,
  "total night calls": 100,
  "total night charge": 8.10,
  "total intl minutes": 10.5,
  "total intl calls": 3,
  "total intl charge": 2.84,
  "customer service calls": 1
}
📤 Sample Response
{
  "Prediction": "High risk of customer churn"
}
🧠 Key Learnings
Importance of data preprocessing
Handling categorical variables using encoding
Building and deploying ML APIs using FastAPI
