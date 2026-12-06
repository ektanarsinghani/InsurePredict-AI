
import streamlit as st
from prediction_helper import predict

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="InsurePredict AI",
    page_icon="🏥",
    layout="wide"
)

# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🏥 InsurePredict AI")

st.subheader(
    "Machine Learning-Based Health Insurance Cost Prediction"
)

st.write(
    "Enter your details below to estimate your health insurance cost."
)

st.divider()

# --------------------------------------------------
# DROPDOWN OPTIONS
# --------------------------------------------------

categorical_options = {
    'Gender': ['Male', 'Female'],
    'Marital Status': ['Unmarried', 'Married'],
    'BMI Category': [
        'Normal', 'Obesity', 'Overweight', 'Underweight'
    ],
    'Smoking Status': [
        'No Smoking', 'Regular', 'Occasional'
    ],
    'Employment Status': [
        'Salaried', 'Self-Employed', 'Freelancer', ''
    ],
    'Region': [
        'Northwest', 'Southeast', 'Northeast', 'Southwest'
    ],
    'Medical History': [
        'No Disease',
        'Diabetes',
        'High blood pressure',
        'Diabetes & High blood pressure',
        'Thyroid',
        'Heart disease',
        'High blood pressure & Heart disease',
        'Diabetes & Thyroid',
        'Diabetes & Heart disease'
    ],
    'Insurance Plan': ['Bronze', 'Silver', 'Gold']
}

# --------------------------------------------------
# USER INPUTS
# --------------------------------------------------

st.header("Personal Information")

row1 = st.columns(3)

with row1[0]:
    age = st.number_input(
        'Age',
        min_value=18,
        max_value=100,
        value=25,
        step=1
    )

with row1[1]:
    number_of_dependants = st.number_input(
        'Number of Dependants',
        min_value=0,
        max_value=20,
        value=0,
        step=1
    )

with row1[2]:
    income_lakhs = st.number_input(
        'Annual Income (Lakhs)',
        min_value=0,
        max_value=200,
        value=5,
        step=1
    )

st.header("Insurance & Employment Details")

row2 = st.columns(3)

with row2[0]:
    genetical_risk = st.number_input(
        'Genetic Risk',
        min_value=0,
        max_value=5,
        value=0,
        step=1
    )

with row2[1]:
    insurance_plan = st.selectbox(
        'Insurance Plan',
        categorical_options['Insurance Plan']
    )

with row2[2]:
    employment_status = st.selectbox(
        'Employment Status',
        categorical_options['Employment Status']
    )

st.header("Health & Lifestyle Details")

row3 = st.columns(3)

with row3[0]:
    gender = st.selectbox(
        'Gender',
        categorical_options['Gender']
    )

with row3[1]:
    marital_status = st.selectbox(
        'Marital Status',
        categorical_options['Marital Status']
    )

with row3[2]:
    bmi_category = st.selectbox(
        'BMI Category',
        categorical_options['BMI Category']
    )

row4 = st.columns(3)

with row4[0]:
    smoking_status = st.selectbox(
        'Smoking Status',
        categorical_options['Smoking Status']
    )

with row4[1]:
    region = st.selectbox(
        'Region',
        categorical_options['Region']
    )

with row4[2]:
    medical_history = st.selectbox(
        'Medical History',
        categorical_options['Medical History']
    )

# --------------------------------------------------
# PREPARE INPUT DATA
# --------------------------------------------------

input_dict = {
    'Age': age,
    'Number of Dependants': number_of_dependants,
    'Income in Lakhs': income_lakhs,
    'Genetical Risk': genetical_risk,
    'Insurance Plan': insurance_plan,
    'Employment Status': employment_status,
    'Gender': gender,
    'Marital Status': marital_status,
    'BMI Category': bmi_category,
    'Smoking Status': smoking_status,
    'Region': region,
    'Medical History': medical_history
}

st.divider()

# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

if st.button('Predict Insurance Cost', type="primary"):

    try:
        with st.spinner("Calculating your estimated insurance cost..."):

            prediction = predict(input_dict)

        st.success("Prediction generated successfully!")

        st.metric(
            label="Estimated Health Insurance Cost",
            value=f"₹{prediction:,.0f}"
        )

    except Exception as e:
        st.error("Unable to generate prediction.")
        st.exception(e)

# --------------------------------------------------
# DISCLAIMER
# --------------------------------------------------

st.divider()

st.caption(
    "Disclaimer: This application provides machine learning-based "
    "estimates for educational purposes only. It does not generate "
    "official insurance quotes or guarantee actual premiums."
)
