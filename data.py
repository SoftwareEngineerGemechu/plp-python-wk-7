# Import necessary libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: Improve plot style with seaborn
sns.set(style="whitegrid")

# ----------------------------
# Task 1: Load and Explore the Dataset
# ----------------------------

try:
    # Load Iris dataset from sklearn
    from sklearn.datasets import load_iris
    iris_raw = load_iris(as_frame=True)
    df = iris_raw.frame  # Contains feature columns + target

    # Rename target column for clarity
    df.rename(columns={'target': 'species'}, inplace=True)

    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("File not found. Please check the dataset path.")
except Exception as e:
    print("Error loading dataset:", e)

# Display first few rows
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Explore data structure
print("\nData types and missing values:")
print(df.info())
print("\nMissing values per column:")
print(df.isnull().sum())

# ----------------------------
# Task 2: Basic Data Analysis
# ----------------------------

# Basic statistics for numerical columns
print("\nDescriptive statistics for numerical columns:")
print(df.describe())

# Group by species and compute mean of numerical features
grouped = df.groupby('species').mean()
print("\nMean values per species:")
print(grouped)

# Optional observation
print("\nObservations:")
print("- Setosa tends to have smaller petal length and petal width.")
print("- Virginica has the largest sepal and petal measurements.")

# ----------------------------
# Task 3: Data Visualization
# ----------------------------

# 1. Line chart: trends of sepal length per species
plt.figure(figsize=(8, 5))
for species_name, species_data in df.groupby('species'):
    plt.plot(species_data.index, species_data['sepal length (cm)'], label=species_name)
plt.title("Sepal Length Trend per Species")
plt.xlabel("Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2. Bar chart: average petal length per species
plt.figure(figsize=(6, 4))
sns.barplot(x=grouped.index, y=grouped['petal length (cm)'])
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.show()

# 3. Histogram: distribution of sepal width
plt.figure(figsize=(6, 4))
plt.hist(df['sepal width (cm)'], bins=10, color='skyblue', edgecolor='black')
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot: relationship between petal length and petal width
plt.figure(figsize=(6, 4))
sns.scatterplot(data=df, x='petal length (cm)', y='petal width (cm)', hue='species', palette='Set1')
plt.title("Petal Length vs Petal Width by Species")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.legend(title='Species')
plt.show()
