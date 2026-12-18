import streamlit as st
import pandas as pd
import joblib

model = joblib.load("loan_app_model.pkl")

st.set_page_config(
    page_title="Loan Eligibility Predictor",
    page_icon="🏦",
    layout="centered"
)

st.title("Loan Eligibility and Credit Risk Prediction")
st.write("Enter the applicant's information below to predict their loan risk.")


st.header("Applicant Information")

# Categorical inputs
contract_type = st.selectbox("Contract Type", ["Cash loans", "Revolving loans"])
gender = st.selectbox("Gender", ["F", "M"])
car = st.selectbox("Owns a Car?", ["Y", "N"])
realty = st.selectbox("Owns a Property?", ["Y", "N"])

income_type = st.selectbox(
    "Income Type",
    ["Working", "Commercial associate", "Pensioner",
     "State servant", "Unemployed", "Student",
     "Businessman", "Maternity leave"]
)

education = st.selectbox(
    "Education Level",
    ["Secondary / secondary special", "Higher education",
     "Incomplete higher", "Lower secondary", "Academic degree"]
)

family_status = st.selectbox(
    "Family Status",
    ["Single / not married", "Married", "Civil marriage",
     "Widow", "Separated", "Unknown"]
)

housing_type = st.selectbox(
    "Housing Type",
    ["House / apartment", "Rented apartment", "With parents",
     "Municipal apartment", "Office apartment", "Co-op apartment"]
)

# Numerical inputs
children = st.number_input("Number of Children", min_value=0, step=1)
income = st.number_input("Total Income", min_value=0.0, value=50000.0)
credit = st.number_input("Credit Amount", min_value=0.0, value=100000.0)
annuity = st.number_input("Loan Annuity", min_value=0.0, value=10000.0)
goods_price = st.number_input("Goods Price", min_value=0.0, value=100000.0)


#prediction button
if st.button("Predict Loan Eligibility"):

    # user inputs
    applicant_data = pd.DataFrame([{
        "NAME_CONTRACT_TYPE": contract_type,
        "CODE_GENDER": gender,
        "FLAG_OWN_CAR": car,
        "FLAG_OWN_REALTY": realty,
        "CNT_CHILDREN": children,
        "AMT_INCOME_TOTAL": income,
        "AMT_CREDIT": credit,
        "AMT_ANNUITY": annuity,
        "AMT_GOODS_PRICE": goods_price,
        "NAME_INCOME_TYPE": income_type,
        "NAME_EDUCATION_TYPE": education,
        "NAME_FAMILY_STATUS": family_status,
        "NAME_HOUSING_TYPE": housing_type
    }])

    
    prediction = model.predict(applicant_data)
    probability = model.predict_proba(applicant_data)

    st.write("Prediction probabilities:", probability)

    
    if prediction[0] == 0:
        st.success("Prediction: Lower Credit Risk")
        st.write("The applicant is predicted not to experience payment difficulties.")
    else:
        st.warning("Prediction: Higher Credit Risk")
        st.write("The applicant is predicted to experience payment difficulties.")

