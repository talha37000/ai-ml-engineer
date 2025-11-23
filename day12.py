import pandas as pd
import numpy as np


df1 = pd.read_csv("sample_students1.csv")
df2 = pd.read_csv("sample_students2.csv")


merged_inner = pd.merge(df1, df2, on="id")
merged_outer = pd.merge(df1, df2, on="id", how="outer")


concat_df = pd.concat([df1, df2], axis=0)


grouped = df1.groupby("class")["score"].mean()


df1["score_plus_bonus"] = df1["score"].apply(lambda x: x + 5)
df1["passed"] = df1["score"].apply(lambda x: "Pass" if x >= 75 else "Fail")


df1_sorted = df1.sort_values(by="score", ascending=False)

print("Merged Inner:\n", merged_inner)
print("Grouped Mean by Class:\n", grouped)
print("Lambda Applied:\n", df1)
print("Sorted:\n", df1_sorted)
