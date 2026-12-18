# Loan Eligibility and Credit Risk Prediction System

# Project Overview

This project involves the development of a machine learning-based system for predicting the likelihood of loan applicants experiencing payment difficulties.

The system uses applicant information to generate credit-risk predictions and provides a simple interactive interface built with Streamlit.

# Objectives

- Explore and preprocess loan applicant data.
- Develop machine learning classification models.
- Compare model performance using evaluation metrics.
- Build an interactive application for credit-risk prediction.

# Dataset

The project uses the Home Credit Default Risk dataset from Kaggle.

Dataset link: https://www.kaggle.com/competitions/home-credit-default-risk

The application training dataset contains 307,511 records and 122 columns.

# Machine Learning Models

Three classification algorithms were developed:

1. Logistic Regression
2. Decision Tree
3. Random Forest

The models were evaluated using accuracy, precision, recall, F1-score and confusion matrices.

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

# Application Features

- Accepts 13 selected applicant characteristics.
- Predicts lower or higher credit risk.
- Displays predictions through a Streamlit interface.

# How to Run the Application

1. Clone or download this repository.
2. Install the required libraries using:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
streamlit run app.py
```

4. Open the local URL displayed in your terminal.

# Important Note

This application is an educational machine learning project. Its predictions indicate potential payment difficulties and should not be interpreted as actual bank loan approval or rejection decisions.