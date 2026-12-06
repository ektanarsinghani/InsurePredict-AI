🏥 InsurePredict AI – Health Insurance Cost Predictor

InsurePredict AI is a machine learning-based web application that predicts estimated health insurance costs using personal, financial, lifestyle, and medical information.

Built with Python and Streamlit, it provides an interactive interface for users to enter their details and receive an estimated insurance cost.

✨ Features

Predicts estimated health insurance costs.

Uses personal, financial, and medical information.

Calculates a normalized medical risk score.

Automatically selects a prediction model based on age.

Interactive and user-friendly Streamlit interface.

Displays predictions in Indian Rupees (₹).

🧠 Machine Learning Models

The project uses two regression models:

Linear Regression: For users aged 25 or below.

XGBoost Regressor: For users above 25.

Feature preprocessing and scaling are performed before generating predictions.

🛠️ Tech Stack

Python

Streamlit

Pandas and NumPy

Scikit-learn

XGBoost

Joblib
