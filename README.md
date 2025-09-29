# Data Analysis and Visualization with Pandas and Matplotlib

## Overview
This project demonstrates data loading, analysis, and visualization using **Python**, **Pandas**, **Matplotlib**, and **Seaborn**.
We use the **Iris dataset**, a classic dataset for classification problems, to explore relationships between flower features and species.

## Objectives
- Load and explore a dataset using Pandas.
- Perform basic statistical analysis and groupings.
- Visualize data using Matplotlib and Seaborn with clear, informative plots.
- Interpret patterns and insights from the dataset.

## Dataset
- **Source:** Iris dataset from `sklearn.datasets.load_iris()`
- **Features:**
  - `sepal length (cm)`
  - `sepal width (cm)`
  - `petal length (cm)`
  - `petal width (cm)`
- **Target:**
  - `species` (Setosa, Versicolor, Virginica)
- **Samples:** 150 rows, no missing values

## Tasks Implemented

### 1. Load and Explore the Dataset
- Loaded dataset into a Pandas DataFrame.
- Displayed the first few rows with `.head()`.
- Explored data types and missing values using `.info()` and `.isnull().sum()`.
- Dataset confirmed clean with no missing values.

### 2. Basic Data Analysis
- Generated descriptive statistics using `.describe()`.
- Grouped data by `species` and calculated mean values for numerical features.
- Observations:
  - Setosa has smaller petal length and width.
  - Virginica has the largest sepal and petal measurements.

### 3. Data Visualization
Created the following plots:

1. **Line Chart** – trends of sepal length per species.
2. **Bar Chart** – average petal length per species.
3. **Histogram** – distribution of sepal width.
4. **Scatter Plot** – petal length vs. petal width colored by species.

All plots include titles, axis labels, and legends for clarity.

### 4. Tools and Libraries
- Python 3.x
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn (for loading Iris dataset)

### 5. How to Run
1. Install required libraries if not already installed:
   ```bash
   pip install pandas matplotlib seaborn scikit-learn
