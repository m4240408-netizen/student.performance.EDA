import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("student_performance.csv")

print("First 5 Rows")
print(df.head())

print("\nDataset Shape")
print(df.shape)

print("\nStatistics")
print(df.describe())

print("\nMissing Values")
print(df.isnull().sum())

# Histogram
plt.figure(figsize=(6,4))
plt.hist(df['Math_Score'])
plt.title("Math Score Distribution")
plt.show()

# Boxplot
plt.figure(figsize=(6,4))
sns.boxplot(x=df['Math_Score'])
plt.title("Math Score Outliers")
plt.show()

# Scatter Plot
plt.figure(figsize=(6,4))
sns.scatterplot(x='Study_Hours',
                y='Math_Score',
                data=df)
plt.title("Study Hours vs Math Score")
plt.show()

# Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True),
            annot=True)
plt.title("Correlation Heatmap")
plt.show()