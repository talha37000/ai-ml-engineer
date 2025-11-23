import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("sample_seaborn.csv")


corr = df.corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')


sns.pairplot(df, hue='class')


sns.kdeplot(df['score'], shade=True)


sns.histplot(df['score'], bins=5, kde=True)

plt.show()
