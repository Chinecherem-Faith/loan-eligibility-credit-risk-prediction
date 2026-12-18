import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn
import streamlit as st
import joblib


print("All libraries imported successfully!")

df = pd.read_csv("dataset/application_train.csv")

print(df.head())

print(df.columns)

print(df.shape)

print(df.info())

print(df.isnull().sum())

print("Total missing values:", df.isnull().sum())

print((df.isnull().sum()/df.size) * 100)

print(df.isnull().sum())

total_missing = df.isnull().sum().sum()
print("Total missing values:", total_missing)

missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)

