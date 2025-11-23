import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("sample_seaborn.csv")


sns.scatterplot(data=df, x="age", y="score", hue="class")


sns.boxplot(x="class", y="score", data=df)


sns.histplot(df['age'], bins=5, kde=True)


sns.pairplot(df, hue="class")

plt.show()
