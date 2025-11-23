import pandas as pd
import numpy as np

df = pd.read_csv("sample_eda.csv")


print(df.head())
print(df.info())
print(df.describe())
print(df['score'].value_counts())


print(df.isnull().sum())


Q1 = df['score'].quantile(0.25)
Q3 = df['score'].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df['score'] < Q1 - 1.5*IQR) | (df['score'] > Q3 + 1.5*IQR)]
print("Outliers:\n", outliers)


print(df['age'].hist())
print(df['score'].hist())


filtered = df[(df['age'] > 20) & (df['score'] > 75)]
print(filtered)
