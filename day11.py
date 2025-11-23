import pandas as pd
import numpy as np

df = pd.read_csv("sample_dirty_data.csv")

print(df.head())
print(df.info())

df["age"].fillna(df["age"].mean(), inplace=True)
df["score"].fillna(0, inplace=True)

df.dropna(how="all", inplace=True)

df.drop_duplicates(inplace=True)

df.rename(columns={"name": "full_name", "score": "exam_score"}, inplace=True)

df_filtered = df[["full_name", "age", "exam_score"]]

outliers = df_filtered[df_filtered["exam_score"] > 100]

df_filtered.to_csv("cleaned_data.csv", index=False)

print("Cleaned Data:\n", df_filtered)
print("Outliers:\n", outliers)
