# ===============================================================
# Analyzing Data with Pandas and Visualizing Results with Matplotlib
# ===============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---- Task 1: Load and Explore the Dataset ----
try:
    # Load the dataset you created (make sure dataset.csv is in the same folder)
    df = pd.read_csv("dataset.csv")
    print("Dataset loaded successfully!\n")
except FileNotFoundError:
    raise FileNotFoundError("dataset.csv not found! Make sure the file is in the same directory.")
except Exception as e:
    raise RuntimeError(f"Error loading dataset: {e}")

# Display first few rows
print("First 5 rows:")
print(df.head(), "\n")

# Explore structure and missing values
print("Dataset Info:")
print(df.info(), "\n")
print("Missing values per column:")
print(df.isnull().sum(), "\n")

# Clean missing values if any
df = df.dropna()

# ---- Task 2: Basic Data Analysis ----
print("Basic Statistics:")
print(df.describe(), "\n")

# Grouping example: Mean sales per product
group_means = df.groupby('Product')['Sales'].mean()
print("Average Sales by Product:")
print(group_means, "\n")

# ---- Task 3: Data Visualization ----
sns.set(style="whitegrid", palette="muted")

# 1️⃣ Line Chart – Total sales trend over time
plt.figure(figsize=(8,4))
plt.plot(df["Date"], df["Sales"], color="blue")
plt.title("Daily Sales Trend")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2️⃣ Bar Chart – Average sales per product
plt.figure(figsize=(6,4))
group_means.plot(kind="bar", color="orange")
plt.title("Average Sales by Product")
plt.xlabel("Product")
plt.ylabel("Average Sales")
plt.tight_layout()
plt.show()

# 3️⃣ Histogram – Profit distribution
plt.figure(figsize=(6,4))
plt.hist(df["Profit"], bins=10, color="purple", edgecolor="black")
plt.title("Profit Distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 4️⃣ Scatter Plot – Sales vs Profit
plt.figure(figsize=(6,4))
plt.scatter(df["Sales"], df["Profit"], alpha=0.7, color="green")
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

# ---- Findings ----
print("""
Key Observations:
1. The dataset shows daily sales across different products and regions.
2. Bar chart reveals which product has the highest average sales.
3. Histogram shows how profit values are distributed.
4. Scatter plot suggests if higher sales generally lead to higher profits.
""")
