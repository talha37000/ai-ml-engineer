import pandas as pd
import numpy as np


df = pd.read_csv("sample_people.csv")


print(df.head())
print(df.info())
print("Shape:", df.shape)
print("Columns:", df.columns)


print("All ages:", df["age"])
print("First row:", df.iloc[0])
print("Rows where score > 80:\n", df[df["score"] > 80])


df["bonus"] = df["score"] * 0.1
df["passed"] = df["score"] >= 75


df["age_group"] = np.where(df["age"] < 25, "Young", "Adult")
df.loc[df["score"] < 60, "score"] = 60  # set minimum score to 60


df_clean = df.drop(columns=["passed"])


df_clean = df_clean.rename(columns={"score": "exam_score"})


df_clean.to_csv("people_output.csv", index=False)

print(df_clean)
